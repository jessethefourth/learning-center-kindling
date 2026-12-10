"""Start the backend with `python -m app` (what `make api` runs).

Host and port come from app/config.py, so there is exactly one place that decides where the
server listens.
"""

import ipaddress

import uvicorn

from app.config import HOST, PORT


def main() -> None:
    if not ipaddress.ip_address(HOST).is_loopback:
        raise SystemExit(f"Refusing to start: HOST {HOST!r} is not a loopback address.")
    uvicorn.run("app.main:app", host=HOST, port=PORT, reload=True, server_header=False)


if __name__ == "__main__":
    main()
