"""Fetch every enabled, verified feed and store new stories (the job behind "refresh")."""

import logging
from collections.abc import Callable
from dataclasses import dataclass, field

from sqlalchemy import delete, or_, select
from sqlalchemy.orm import Session, sessionmaker

from app.db.models import NewsItem, NewsTag, Setting
from app.db.session import transaction
from app.kb.store import KBStore
from app.services.fetch import FetchError, fetch
from app.services.news import Tagger, cutoff, parse_feed, utc_now

logger = logging.getLogger("kindling")


@dataclass
class RefreshReport:
    added: int = 0
    purged: int = 0
    errors: dict[str, str] = field(default_factory=dict)  # source id -> short reason


def enabled_sources(store: KBStore, session: Session):  # noqa: ANN201
    row = session.get(Setting, "disabled_feeds")
    disabled = set(row.value) if row else set()
    return [n for n in store.kb.news_sources if n.verified and n.id not in disabled]


def purge_old(session: Session) -> int:
    """Delete stories older than 30 days (by publish date, or fetch date if there isn't one)."""
    old = cutoff(utc_now())
    ids = list(
        session.scalars(
            select(NewsItem.id).where(
                or_(
                    NewsItem.published_at < old,
                    (NewsItem.published_at.is_(None)) & (NewsItem.fetched_at < old),
                )
            )
        )
    )
    if ids:
        session.execute(delete(NewsTag).where(NewsTag.news_id.in_(ids)))
        session.execute(delete(NewsItem).where(NewsItem.id.in_(ids)))
    return len(ids)


def refresh_all(
    store: KBStore, factory: sessionmaker[Session], fetcher: Callable[[str], bytes] = fetch
) -> RefreshReport:
    report = RefreshReport()
    tagger = Tagger(store.kb.topics)
    old = cutoff(utc_now())
    with factory() as session:
        sources = enabled_sources(store, session)
    for src in sources:
        try:
            stories = parse_feed(fetcher(src.url))
        except FetchError as exc:
            report.errors[src.id] = str(exc)
            logger.warning("news: %s: %s", src.id, exc)
            continue
        except Exception:  # a malformed feed must not stop the others
            report.errors[src.id] = "could not parse"
            logger.exception("news: %s: parse failure", src.id)
            continue
        with transaction(factory) as session:
            for st in stories:
                if st.published_at and st.published_at < old:
                    continue
                if session.scalar(select(NewsItem.id).where(NewsItem.url == st.url)):
                    continue
                item = NewsItem(
                    source_id=src.id,
                    url=st.url,
                    title=st.title,
                    summary_text=st.summary,
                    lang=src.lang,
                    published_at=st.published_at,
                )
                session.add(item)
                session.flush()
                for topic in sorted(tagger.tags(f"{st.title} {st.summary}")):
                    session.add(NewsTag(news_id=item.id, topic_id=topic))
                report.added += 1
    with transaction(factory) as session:
        report.purged = purge_old(session)
        session.merge(Setting(key="news_last_refresh", value=utc_now().isoformat()))
    logger.info(
        "news: +%d stories, %d purged, %d feed errors",
        report.added,
        report.purged,
        len(report.errors),
    )
    return report
