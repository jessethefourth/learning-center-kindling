"""Start the backend: `python -m app` (`make api`) or `python -m app --serve` (`make serve`).

Development (`make api`): auto-reloads when code changes; the frontend comes from Vite (`make web`).
Production (`make serve`): no auto-reload, and the backend serves the built frontend itself under
the strict security headers.

Host and port come from app/config.py, so there is exactly one place that decides where the
server listens.
"""

import argparse
import ipaddress
import os

import uvicorn

from app.config import HOST, PORT


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m app")
    parser.add_argument("--serve", action="store_true", help="production mode (no reload)")
    args = parser.parse_args()
    if not ipaddress.ip_address(HOST).is_loopback:
        raise SystemExit(f"Refusing to start: HOST {HOST!r} is not a loopback address.")
    if args.serve:
        os.environ["KINDLING_SERVE_FRONTEND"] = "1"  # read by app.config when app.main loads
    uvicorn.run("app.main:app", host=HOST, port=PORT, reload=not args.serve, server_header=False)


if __name__ == "__main__":
    main()
