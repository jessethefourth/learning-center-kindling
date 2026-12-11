"""Settings for the Kindling backend, kept in one place.

The host is deliberately hard-coded to loopback (127.0.0.1): only programs on this computer can
reach the server. A test fails if anyone changes it (see tests/test_security_baseline.py).
"""

import os
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000

# Host headers we accept. Anything else is rejected, which blocks "DNS rebinding" attacks where a
# malicious website tricks the browser into talking to a server on localhost under another name.
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# Pages allowed to send writes (POST/PUT) to the API: the backend itself and the Vite dev server.
DEV_PORT = 5173
ALLOWED_ORIGINS = {f"http://{h}:{p}" for h in ALLOWED_HOSTS for p in (PORT, DEV_PORT)}

# Repository root: backend/app/config.py -> up three levels.
REPO_ROOT = Path(__file__).resolve().parents[2]
KB_DIR = REPO_ROOT / "kb"
DATA_DIR = REPO_ROOT / "data"

# The owner's progress database. Tests point KINDLING_DB_PATH at a temporary file so they never
# touch real progress (see tests/conftest.py).
DB_PATH = Path(os.environ.get("KINDLING_DB_PATH", DATA_DIR / "kindling.sqlite"))

# Fetch news in the background (at most hourly) while the server runs. Tests turn it off.
NEWS_AUTO = os.environ.get("KINDLING_NEWS_AUTO", "1") == "1"
NEWS_INTERVAL_S = 60 * 60

# Request body limits: 1 MB for normal writes, more for restoring a backup.
MAX_BODY_BYTES = 1_000_000
MAX_IMPORT_BYTES = 50_000_000

# `make serve` (production mode): the backend also serves the built frontend from frontend/dist,
# under the same strict security headers as the API, with no auto-reload.
FRONTEND_DIST = REPO_ROOT / "frontend" / "dist"


def frontend_dist_from_env() -> Path | None:
    """Read at app creation, not at import, so `python -m app --serve` can switch it on first."""
    return FRONTEND_DIST if os.environ.get("KINDLING_SERVE_FRONTEND", "0") == "1" else None
