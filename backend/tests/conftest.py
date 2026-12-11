"""Shared test setup.

Point the app at a throwaway database *before* any test imports it, so tests never read or
change the owner's real progress in data/kindling.sqlite.
"""

import os
import tempfile
from pathlib import Path

_TMP = Path(tempfile.mkdtemp(prefix="kindling-test-"))
os.environ["KINDLING_DB_PATH"] = str(_TMP / "data" / "kindling.sqlite")
