"""Alembic's runner: applies the migration files in versions/ to the database.

The app calls this at startup and hands over an open connection (app/db/session.py). Running
`uv run alembic ...` by hand works too; then it opens the database at app.config.DB_PATH.
"""

from alembic import context
from sqlalchemy import create_engine

from app.config import DB_PATH
from app.db.models import Base
from app.db.session import prepare_db_file

target_metadata = Base.metadata


def _run(connection) -> None:  # noqa: ANN001
    # render_as_batch: SQLite can't change most columns in place, so Alembic rebuilds the table.
    context.configure(connection=connection, target_metadata=target_metadata, render_as_batch=True)
    with context.begin_transaction():
        context.run_migrations()


connection = context.config.attributes.get("connection")
if connection is not None:
    _run(connection)
else:
    prepare_db_file(DB_PATH)  # same owner-only permissions as when the app creates it
    with create_engine(f"sqlite:///{DB_PATH}").connect() as conn:
        _run(conn)
        conn.commit()
