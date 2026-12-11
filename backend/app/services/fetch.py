"""The app's only outbound internet access: fetching news feeds (docs/SECURITY.md baseline #8).

Fetching a URL from a server is risky in a particular way, called SSRF (server-side request
forgery). If a feed URL, or a redirect from it, pointed at `http://127.0.0.1:8000/...` or your
router at `192.168.1.1`, the app would be making requests *inside* your network for someone else.
The rules:
- HTTPS only, for the first URL and for every redirect.
- At most 3 redirects, and each one is checked again from scratch.
- Refuse private, loopback, link-local and other non-public addresses. This is checked twice: when
  the name is looked up, and again on the address the connection *actually* reached. The second
  check defeats "DNS rebinding", where a name answers with a public address for the first check and
  a private one for the connection.
- 10-second timeout, and a 2 MB cap enforced while reading (a huge or endless response is cut off).
- Proxy settings from the environment are ignored, so the address checked is the real server.
"""

import ipaddress
import socket
from urllib.parse import urljoin, urlsplit

import httpx

TIMEOUT_S = 10.0
MAX_BYTES = 2 * 1024 * 1024
MAX_REDIRECTS = 3
USER_AGENT = "Kindling-feed-reader/1.0 (personal, hourly at most)"


class FetchError(Exception):
    pass


def _is_public(ip: str) -> bool:
    addr = ipaddress.ip_address(ip.split("%", 1)[0])
    if isinstance(addr, ipaddress.IPv6Address) and addr.ipv4_mapped:
        addr = addr.ipv4_mapped
    return addr.is_global and not addr.is_multicast


def check_url(url: str) -> str:
    """Refuse non-HTTPS URLs and hosts that resolve to non-public addresses. Returns the host."""
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname:
        raise FetchError("only https:// URLs are allowed")
    if parts.username or parts.password:
        raise FetchError("URLs with credentials are not allowed")
    try:
        infos = socket.getaddrinfo(parts.hostname, parts.port or 443, proto=socket.IPPROTO_TCP)
    except socket.gaierror as exc:
        raise FetchError(f"can't resolve {parts.hostname}") from exc
    for info in infos:
        if not _is_public(str(info[4][0])):
            raise FetchError(f"{parts.hostname} resolves to a non-public address")
    return parts.hostname


def _check_connected(response: httpx.Response) -> None:
    stream = response.extensions.get("network_stream")
    addr = stream.get_extra_info("server_addr") if stream is not None else None
    if not addr or not _is_public(str(addr[0])):
        raise FetchError("connected to a non-public address")


def fetch(url: str, client: httpx.Client | None = None) -> bytes:
    """GET a feed safely. Raises FetchError with a short reason on any refusal or failure."""
    own = client is None
    client = client or httpx.Client(
        timeout=TIMEOUT_S,
        follow_redirects=False,
        trust_env=False,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/rss+xml, application/atom+xml, application/xml;q=0.9, */*;q=0.5",
        },
    )
    try:
        for _ in range(MAX_REDIRECTS + 1):
            check_url(url)
            with client.stream("GET", url) as response:
                _check_connected(response)
                if response.is_redirect:
                    location = response.headers.get("location")
                    if not location:
                        raise FetchError("redirect without a location")
                    url = urljoin(url, location)
                    continue
                if response.status_code != 200:
                    raise FetchError(f"HTTP {response.status_code}")
                declared = response.headers.get("content-length")
                if declared and declared.isdigit() and int(declared) > MAX_BYTES:
                    raise FetchError("response too large")
                body = bytearray()
                for chunk in response.iter_bytes():
                    body += chunk
                    if len(body) > MAX_BYTES:
                        raise FetchError("response too large")
                return bytes(body)
        raise FetchError("too many redirects")
    except httpx.HTTPError as exc:
        raise FetchError(type(exc).__name__) from exc
    finally:
        if own:
            client.close()
