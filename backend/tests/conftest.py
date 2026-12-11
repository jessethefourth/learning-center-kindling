"""Shared test setup.

Point the app at a throwaway database *before* any test imports it, so tests never read or
change the owner's real progress in data/kindling.sqlite.
"""

import atexit
import os
import shutil
import tempfile
from pathlib import Path

_TMP = Path(tempfile.mkdtemp(prefix="kindling-test-"))
atexit.register(shutil.rmtree, _TMP, ignore_errors=True)  # tidy up when pytest exits
os.environ["KINDLING_NEWS_AUTO"] = "0"  # never fetch real feeds in tests
os.environ["KINDLING_DB_PATH"] = str(_TMP / "data" / "kindling.sqlite")
