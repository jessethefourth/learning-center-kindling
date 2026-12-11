"""Open the SQLite database safely and bring its tables up to date.

Least privilege on files (docs/SECURITY.md baseline #6): the database holds the owner's personal
learning history, so only the owner's user account may read it.
- The `data/` folder is mode 700 (rwx------): other users can't even list it.
- The database file is mode 600 (rw-------): only the owner can read or write it.
The file is *created* with mode 600, so there is never a moment when it's readable by others.
If the modes are looser than that (say, after copying the file), they are tightened at startup.

SQLite's helper files (`-wal`, `-shm`) copy the database file's permissions automatically.
"""

import logging
import os
import stat
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker

logger = logging.getLogger("kindling")

MIGRATIONS_DIR = Path(__file__).resolve().parents[2] / "migrations"
DIR_MODE = 0o700
FILE_MODE = 0o600


def _tighten(path: Path, mode: int) -> None:
    current = stat.S_IMODE(path.stat().st_mode)
    if current & ~mode:  # any permission bit beyond the allowed ones
        logger.warning("tightening permissions on %s from %o to %o", path, current, mode)
        path.chmod(mode)


def prepare_db_file(db_path: Path) -> None:
    """Create data/ and the database file with owner-only permissions."""
    if db_path.is_symlink() or db_path.parent.is_symlink():
        raise RuntimeError(f"{db_path}: the database and its folder must not be symbolic links")
    db_path.parent.mkdir(mode=DIR_MODE, parents=True, exist_ok=True)
    _tighten(db_path.parent, DIR_MODE)
    if not db_path.exists():
        # O_EXCL: fail rather than reuse a file someone else created in the meantime.
        fd = os.open(db_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, FILE_MODE)
        os.close(fd)
    _tighten(db_path, FILE_MODE)


def _on_connect(dbapi_connection, _record) -> None:  # noqa: ANN001 - DB-API types vary
    cur = dbapi_connection.cursor()
    cur.execute("PRAGMA foreign_keys = ON")  # SQLite ignores foreign keys unless asked
    cur.execute("PRAGMA journal_mode = WAL")  # safer writes; readers don't block the writer
    cur.close()


def run_migrations(engine: Engine) -> None:
    """Apply any migrations the database hasn't had yet (`alembic upgrade head`)."""
    cfg = Config()
    cfg.set_main_option("script_location", str(MIGRATIONS_DIR))
    with engine.begin() as connection:
        cfg.attributes["connection"] = connection
        command.upgrade(cfg, "head")


def init_db(db_path: Path) -> sessionmaker[Session]:
    """Prepare the file, connect, migrate, and return a factory for database sessions."""
    prepare_db_file(db_path)
    engine = create_engine(f"sqlite:///{db_path}")
    event.listen(engine, "connect", _on_connect)
    run_migrations(engine)
    return sessionmaker(engine, expire_on_commit=False)


@contextmanager
def transaction(factory: sessionmaker[Session]) -> Iterator[Session]:
    """A session that commits if the block finishes and rolls back everything if it fails.

    All or nothing: a crash halfway through never leaves half-written progress.
    """
    with factory() as session, session.begin():
        yield session
