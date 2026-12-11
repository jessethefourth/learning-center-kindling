"""News: parse feeds, keep plain text only, tag stories to topics, forget them after 30 days.

Feeds are untrusted input from the internet. A feed's "summary" can contain any HTML, including
scripts. So nothing from a feed is ever stored as HTML: tags are stripped (nh3 with an empty
allow-list), entities are decoded into plain characters, and the text is length-capped. The page
then shows it as text, so even a leftover `<` is just a character.
"""

import html
import re
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from urllib.parse import urlsplit

import feedparser
import nh3

from app.kb.models import Topic

TITLE_MAX = 300
SUMMARY_MAX = 1000
URL_MAX = 2000
KEEP_DAYS = 30


def plain_text(raw: str | None, limit: int) -> str:
    """HTML or text in, safe plain text out: no tags, decoded entities, collapsed spaces, capped."""
    if not raw:
        return ""
    no_tags = nh3.clean(raw, tags=set(), strip_comments=True)
    text = " ".join(html.unescape(no_tags).split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def safe_link(url: str | None) -> str | None:
    if not url or len(url) > URL_MAX:
        return None
    parts = urlsplit(url.strip())
    if parts.scheme not in ("http", "https") or not parts.netloc:
        return None  # no javascript:, data:, file: and so on
    return url.strip()


@dataclass
class Story:
    url: str
    title: str
    summary: str
    published_at: datetime | None
    topics: set[str] = field(default_factory=set)


def _when(entry) -> datetime | None:  # noqa: ANN001 - feedparser's dict-like entry
    for key in ("published_parsed", "updated_parsed"):
        t = entry.get(key)
        if t:
            try:
                return datetime(*t[:6])  # feedparser gives UTC struct_time
            except (TypeError, ValueError):
                return None
    return None


def parse_feed(data: bytes, limit: int = 100) -> list[Story]:
    """Turn feed bytes into plain-text stories. Bad entries are skipped, not fatal."""
    parsed = feedparser.parse(data)  # bytes in: feedparser makes no network requests itself
    out: list[Story] = []
    for entry in parsed.entries[:limit]:
        link = safe_link(entry.get("link"))
        title = plain_text(entry.get("title"), TITLE_MAX)
        if not link or not title:
            continue
        out.append(
            Story(
                url=link,
                title=title,
                summary=plain_text(entry.get("summary") or entry.get("description"), SUMMARY_MAX),
                published_at=_when(entry),
            )
        )
    return out


class Tagger:
    """Tag stories to topics by whole-word keyword matches (no AI, per docs/SPEC.md)."""

    def __init__(self, topics: list[Topic]) -> None:
        self.patterns: list[tuple[str, re.Pattern[str]]] = []
        for t in topics:
            words = [k for k in t.keywords if len(k) >= 3]
            if t.retired or not words:
                continue
            alternatives = "|".join(re.escape(k) for k in sorted(words, key=len, reverse=True))
            self.patterns.append((t.id, re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.I)))

    def tags(self, text: str) -> set[str]:
        return {topic for topic, pat in self.patterns if pat.search(text)}


def cutoff(now: datetime) -> datetime:
    return now - timedelta(days=KEEP_DAYS)


def utc_now() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)
