import socket
from datetime import timedelta
from html.parser import HTMLParser
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient

from app.db.models import NewsItem
from app.kb.models import Topic, TopicUtility
from app.main import create_app
from app.services import fetch as F
from app.services.news import Tagger, parse_feed, plain_text, safe_link, utc_now
from tests.content_kb import make_content_kb

FEED = (Path(__file__).parent / "fixtures" / "feeds" / "malicious.xml").read_bytes()
PUBLIC = "93.184.215.14"


# ---------- plain text only ----------


def _has_elements(text):
    found = []

    class P(HTMLParser):
        def handle_starttag(self, tag, attrs):
            found.append(tag)

    P().feed(text)
    return found


def test_malicious_feed_becomes_inert_plain_text():
    stories = parse_feed(FEED)
    assert [s.url for s in stories][:2] == [
        "https://news.example/subnet-masks",
        "https://news.example/ransomware",
    ]  # the javascript: link item is dropped
    first = stories[0]
    for text in (first.title, first.summary):
        # Whatever survives is characters, not markup, and the page renders it as text anyway.
        assert "onerror" not in text and "javascript:" not in text and "steal()" not in text
    assert "Bold claim about DNS & DHCP." in first.summary
    assert _has_elements(first.summary) == []


@pytest.mark.parametrize(
    "url",
    ["javascript:alert(1)", "data:text/html,x", "file:///etc/passwd", "ftp://x/y", "", "https://"],
)
def test_unsafe_links_are_refused(url):
    assert safe_link(url) is None


def test_plain_text_caps_length():
    assert len(plain_text("word " * 1000, 50)) <= 50


# ---------- tagging ----------


def _topic(tid, keywords):
    return Topic(
        id=tid,
        title=tid,
        field=tid.split(".")[0],
        summary="s",
        prereqs=[],
        difficulty=1,
        est_hours=1,
        utility=TopicUtility(everyday=1, civic=1, demand=1),
        keywords=keywords,
    )


def test_tagger_matches_whole_words_only():
    t = Tagger([_topic("net.dns", ["DNS", "resolver"]), _topic("sec.ir", ["ransomware"])])
    assert t.tags("New DNS resolver flaw") == {"net.dns"}
    assert t.tags("DNSSEC rollout") == set()  # not a whole-word match
    assert t.tags("Ransomware hits hospital") == {"sec.ir"}


# ---------- SSRF-safe fetching ----------


class FakeStream:
    def __init__(self, ip):
        self.ip = ip

    def get_extra_info(self, name):
        return (self.ip, 443) if name == "server_addr" else None


def fake_client(routes):
    """routes: url -> (status, headers, body, connected_ip)."""

    def handler(request):
        status, headers, body, ip = routes[str(request.url)]
        return httpx.Response(
            status, headers=headers, content=body, extensions={"network_stream": FakeStream(ip)}
        )

    return httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=False)


@pytest.fixture
def public_dns(monkeypatch):
    def fake(host, port, *a, **k):
        ip = {"localhost": "127.0.0.1", "intranet.example": "10.0.0.5"}.get(host, PUBLIC)
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", (ip, port))]

    monkeypatch.setattr(F.socket, "getaddrinfo", fake)


def test_fetch_ok(public_dns):
    c = fake_client({"https://feeds.example/rss": (200, {}, b"<rss/>", PUBLIC)})
    assert F.fetch("https://feeds.example/rss", c) == b"<rss/>"


@pytest.mark.parametrize(
    "url",
    [
        "http://feeds.example/rss",
        "https://localhost/rss",
        "https://intranet.example/rss",
        "https://user:pw@feeds.example/rss",
        "ftp://feeds.example/rss",
    ],
)
def test_fetch_refuses_bad_targets(public_dns, url):
    with pytest.raises(F.FetchError):
        F.fetch(url, fake_client({}))


@pytest.mark.parametrize(
    "ip",
    [
        "127.0.0.1",
        "10.1.2.3",
        "192.168.1.1",
        "169.254.169.254",
        "::1",
        "fe80::1",
        "::ffff:127.0.0.1",
    ],
)
def test_non_public_addresses_are_refused(ip):
    assert not F._is_public(ip)


def test_dns_rebinding_is_caught_after_connecting(public_dns):
    # The name looked public when checked, but the connection landed on a private address.
    c = fake_client({"https://feeds.example/rss": (200, {}, b"<rss/>", "192.168.1.1")})
    with pytest.raises(F.FetchError, match="non-public"):
        F.fetch("https://feeds.example/rss", c)


def test_redirects_are_rechecked(public_dns):
    to_http = fake_client(
        {"https://feeds.example/a": (301, {"location": "http://feeds.example/b"}, b"", PUBLIC)}
    )
    with pytest.raises(F.FetchError, match="https"):
        F.fetch("https://feeds.example/a", to_http)
    to_private = fake_client(
        {"https://feeds.example/a": (302, {"location": "https://intranet.example/x"}, b"", PUBLIC)}
    )
    with pytest.raises(F.FetchError, match="non-public"):
        F.fetch("https://feeds.example/a", to_private)


def test_too_many_redirects(public_dns):
    routes = {
        f"https://feeds.example/{i}": (302, {"location": f"/{i + 1}"}, b"", PUBLIC)
        for i in range(6)
    }
    with pytest.raises(F.FetchError, match="too many"):
        F.fetch("https://feeds.example/0", fake_client(routes))


def test_size_cap(public_dns):
    big = b"x" * (F.MAX_BYTES + 1)
    declared = fake_client(
        {"https://feeds.example/big": (200, {"content-length": str(len(big))}, big, PUBLIC)}
    )
    with pytest.raises(F.FetchError, match="too large"):
        F.fetch("https://feeds.example/big", declared)


# ---------- refresh, storage and API ----------


@pytest.fixture
def app(tmp_path):
    kb = make_content_kb(tmp_path)
    src = kb / "news_sources.yaml"
    src.write_text(src.read_text().replace("verified: false", "verified: true"))
    app = create_app(kb_dir=kb, db_path=tmp_path / "k.sqlite", news_auto=False)
    calls = []

    def fake_fetch(url):
        calls.append(url)
        if "krebs" in url:
            raise F.FetchError("HTTP 503")
        return FEED

    app.state.fetcher = fake_fetch
    app.state.fetch_calls = calls
    return app


@pytest.fixture
def client(app):
    return TestClient(app, base_url="http://127.0.0.1:8000")


def test_refresh_stores_tags_dedups_and_skips_old(app, client):
    r = client.post("/api/news/refresh", json={}).json()
    assert (
        r["added"] == 2
    )  # same two stories from several feeds are stored once; the old one is skipped
    assert "krebs" in r["errors"]  # one failing feed doesn't stop the rest
    news = client.get("/api/news").json()
    assert {n["title"] for n in news} >= {"Ransomware incident at a hospital"}
    ransom = next(n for n in news if "Ransomware" in n["title"])
    assert "sec.incident_response" in ransom["topics"]


def test_refresh_is_rate_limited(client):
    assert client.post("/api/news/refresh", json={}).status_code == 200
    assert client.post("/api/news/refresh", json={}).status_code == 429


def test_disabled_and_unverified_feeds_are_not_fetched(app, client):
    client.put("/api/settings", json={"disabled_feeds": ["bbc_world"]})
    client.post("/api/news/refresh", json={})
    assert not any("bbci.co.uk/news/world" in u for u in app.state.fetch_calls)
    sources = client.get("/api/news/sources").json()["sources"]
    assert next(s for s in sources if s["id"] == "bbc_world")["enabled"] is False


def test_old_stories_are_purged(app, client):
    client.post("/api/news/refresh", json={})
    with app.state.db() as s:
        item = s.query(NewsItem).first()
        item.published_at = utc_now() - timedelta(days=31)
        s.commit()
    from app.db.models import Setting

    with app.state.db() as s:  # let the rate limit pass
        s.merge(
            Setting(key="news_last_refresh", value=(utc_now() - timedelta(hours=1)).isoformat())
        )
        s.commit()
    assert client.post("/api/news/refresh", json={}).json()["purged"] == 1


def test_news_filters(client):
    client.post("/api/news/refresh", json={})
    assert all(n["lang"] == "es" for n in client.get("/api/news?lang=es").json())
    by_field = client.get("/api/news?field=sec").json()
    assert by_field and all(any(t.startswith("sec.") for t in n["topics"]) for n in by_field)
    assert client.get("/api/news?lang=fr").status_code == 422
    assert client.get("/api/news?field=../x").status_code == 422


def test_today_shows_news_for_active_topics(client):
    client.post("/api/news/refresh", json={})
    # sec.incident_response is `learning` from the placement import
    plan = client.get("/api/today?minutes=60").json()
    assert "news" in [i["kind"] for i in plan["items"]]


def test_today_news_mixes_tagged_and_spanish(client):
    client.post("/api/news/refresh", json={})
    # es.past_tenses is `learning` from placement, so Spanish practice is active
    news = [i for i in client.get("/api/today?minutes=60").json()["items"] if i["kind"] == "news"]
    whys = [i["why"] for i in news]
    assert "Tagged to topics you're studying" in whys
    assert whys.count("Spanish reading practice") <= max(1, 5 // 3)


def test_xml_entity_bomb_is_not_expanded():
    ents = '<!ENTITY a0 "lol">' + "".join(
        f'<!ENTITY a{i} "{f"&a{i - 1};" * 10}">' for i in range(1, 10)
    )
    bomb = (
        f'<?xml version="1.0"?><!DOCTYPE rss [{ents}]><rss version="2.0"><channel><item>'
        "<title>&a9;</title><link>https://x.example/a</link></item></channel></rss>"
    ).encode()
    assert all(len(s.title) < 1000 for s in parse_feed(bomb))  # not a billion "lol"s


def test_external_entities_are_not_resolved():
    xxe = (
        b'<?xml version="1.0"?><!DOCTYPE rss [<!ENTITY x SYSTEM "file:///etc/passwd">]>'
        b'<rss version="2.0"><channel><item><title>T &x;</title><link>https://x.example/b</link>'
        b"</item></channel></rss>"
    )
    assert all("root:" not in s.title for s in parse_feed(xxe))
