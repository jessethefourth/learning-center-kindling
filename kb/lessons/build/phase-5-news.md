---
id: build.phase5_news
title: "Fetching the news without letting the internet in"
teaches: [web.http_apis, web.python_basics, sec.appsec_owasp, sec.network_defense, net.ports_protocols]
phase: 5
est_minutes: 45
---

## What we built
Kindling now reads the news. Every hour while it runs, and when you press **Refresh now**, the
backend fetches seven RSS feeds: BBC World, NPR, Krebs on Security, The Hacker News, Ars Technica,
Federal Reserve press releases and BBC Mundo. It keeps each story as plain text and tags it to topics
by keyword. The **News** page filters by field and language, and Spanish stories have a
**reading practice** view. The Today screen shows a few stories tied to topics you're studying.
Stories are deleted after 30 days.

This is the first time the app reaches *out* to the internet, so most of this phase is about doing
that safely.

## The key idea: the delivery door
A restaurant takes deliveries, but the back door isn't left open. Deliveries come from approved
suppliers only. Someone checks the truck at the door. Nothing goes on the shelf until it's been
inspected. And if a driver says "actually, take this to the office upstairs", you don't follow them.

The feed fetcher works the same way:
- **Approved suppliers:** only verified HTTPS feeds listed in `kb/news_sources.yaml`.
- **Checked at the door:** the address the connection actually reached must be on the public internet.
- **Inspected before shelving:** feed text is stripped to plain text. It's never stored as HTML.
- **Don't follow the driver upstairs:** every redirect is re-checked, and there are at most 3.

## Look at the code

**1. Two address checks, before and after connecting (`backend/app/services/fetch.py`)**
```python
def check_url(url: str) -> str:
    ...
    for info in infos:
        if not _is_public(str(info[4][0])):
            raise FetchError(f"{parts.hostname} resolves to a non-public address")

def _check_connected(response: httpx.Response) -> None:
    addr = stream.get_extra_info("server_addr")
    if not addr or not _is_public(str(addr[0])):
        raise FetchError("connected to a non-public address")
```
- `check_url` looks up the name and refuses private (192.168.x.x, 10.x), loopback (127.x) and
  link-local (169.254.x.x) addresses.
- `_check_connected` checks again, on the address the socket really reached. A name can answer one
  address when you check it and another a second later. That's **DNS rebinding**, and only the second
  check catches it.

**2. A size cap enforced while reading**
```python
for chunk in response.iter_bytes():
    body += chunk
    if len(body) > MAX_BYTES:
        raise FetchError("response too large")
```
Don't trust the server's stated size; count what actually arrives. An endless response is cut off at
2 MB, and the 10-second timeout handles one that's merely slow.

**3. Plain text only (`backend/app/services/news.py`)**
```python
no_tags = nh3.clean(raw, tags=set(), strip_comments=True)
text = " ".join(html.unescape(no_tags).split())
```
An empty allow-list (`tags=set()`) means *every* tag is removed. Then entities like `&amp;` become `&`.
The page shows the result as text, so even a leftover `<` is just a character on screen.

**4. Tagging without AI**
```python
re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.I)
```
A *regular expression* that matches a topic's keywords only as whole words. "DNS" tags a story;
"DNSSEC" doesn't. It's simple, predictable and free.

## Security angle
- **SSRF (server-side request forgery)** (Security+: application attacks). When a server fetches URLs, an
  attacker may try to make it fetch *internal* ones: your router's admin page, or a cloud server's
  metadata address `169.254.169.254`. The defenses are an allow-list of sources, HTTPS only, public
  addresses only (checked twice) and re-checked redirects. Tests cover each refusal with a fake
  network, so they never touch the real internet.
- **Untrusted input from the internet.** A feed fixture packed with `<script>`, `onerror=`, a
  `javascript:` link and an `<iframe>` comes out as harmless text. The `javascript:` story is dropped
  entirely.
- **Being a good neighbor.** Refreshing is limited to hourly automatically and once per 5 minutes by
  hand (429 "Too Many Requests" otherwise), and the requests carry an honest User-Agent.
- **No new listener.** Fetching is outbound only. `ss -tlnp` still shows only 127.0.0.1:8000.

## Try it
1. Open **News**, filter to *Español*, and open **Reading practice** on one story. Read it twice and
   summarize it out loud using the past tense.
2. Press **Refresh now** twice. *Expected:* the second press says to wait 5 minutes. That's the 429.
3. Watch the backend's terminal after a refresh: `news: +N stories, 0 purged, 0 feed errors`.
4. Stretch: in `backend/tests/test_news.py`, find `test_dns_rebinding_is_caught_after_connecting`.
   Change `"192.168.1.1"` to a public address like `"93.184.215.14"` and run `make test`.
   *Expected:* that test now fails, because the fetch succeeds. Change it back.

## Check yourself
1. What is SSRF, and why does a news reader need to worry about it?
2. Why check the address *after* connecting as well as before?
3. Why count bytes while reading instead of trusting the Content-Length header?
4. A feed's summary contains `<img src=x onerror=alert(1)>`. What does Kindling store?
5. Why is refreshing limited to once every 5 minutes?

(Also in `kb/quizzes/build.phase5_news.yaml`.)
