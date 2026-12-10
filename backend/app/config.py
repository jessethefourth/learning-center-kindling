"""Settings for the Kindling backend, kept in one place.

The host is deliberately hard-coded to loopback (127.0.0.1): only programs on this computer can
reach the server. A test fails if anyone changes it (see tests/test_security_baseline.py).
"""

from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000

# Host headers we accept. Anything else is rejected, which blocks "DNS rebinding" attacks where a
# malicious website tricks the browser into talking to a server on localhost under another name.
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# Repository root: backend/app/config.py -> up three levels.
REPO_ROOT = Path(__file__).resolve().parents[2]
KB_DIR = REPO_ROOT / "kb"
DATA_DIR = REPO_ROOT / "data"
