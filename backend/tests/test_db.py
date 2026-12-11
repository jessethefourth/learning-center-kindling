import stat

from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from sqlalchemy import inspect

from app.db.models import Base, Mastery
from app.db.session import init_db, transaction


def _mode(path):
    return stat.S_IMODE(path.stat().st_mode)


def test_new_database_is_owner_only(tmp_path):
    db = tmp_path / "data" / "k.sqlite"
    init_db(db)
    assert _mode(db) == 0o600
    assert _mode(db.parent) == 0o700


def test_loose_permissions_are_tightened(tmp_path):
    db = tmp_path / "data" / "k.sqlite"
    init_db(db)
    db.chmod(0o644)
    db.parent.chmod(0o755)
    init_db(db)
    assert _mode(db) == 0o600
    assert _mode(db.parent) == 0o700


def test_symlinked_database_is_refused(tmp_path):
    real = tmp_path / "elsewhere.sqlite"
    real.touch()
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "k.sqlite").symlink_to(real)
    try:
        init_db(tmp_path / "data" / "k.sqlite")
    except RuntimeError:
        return
    raise AssertionError("a symlinked database should be refused")


def test_migrations_create_the_tables(tmp_path):
    factory = init_db(tmp_path / "k.sqlite")
    names = set(inspect(factory.kw["bind"]).get_table_names())
    assert {"mastery", "activity", "settings", "alembic_version"} <= names


def test_migrations_match_the_models(tmp_path):
    # If someone edits app/db/models.py without writing a migration, this fails.
    factory = init_db(tmp_path / "k.sqlite")
    with factory.kw["bind"].connect() as conn:
        diff = compare_metadata(MigrationContext.configure(conn), Base.metadata)
    assert diff == []


def test_database_rejects_an_invalid_state(tmp_path):
    factory = init_db(tmp_path / "k.sqlite")
    try:
        with transaction(factory) as s:
            s.add(Mastery(topic_id="net.x", state="genius", confidence=0.5, source="manual"))
    except Exception as exc:  # sqlite3.IntegrityError wrapped by SQLAlchemy
        assert "CHECK constraint failed" in str(exc)
        return
    raise AssertionError("the CHECK constraint should have refused 'genius'")


def test_progress_survives_reopening(tmp_path):
    db = tmp_path / "k.sqlite"
    with transaction(init_db(db)) as s:
        s.add(Mastery(topic_id="net.x", state="learning", confidence=0.2, source="manual"))
    with init_db(db)() as s:
        assert s.get(Mastery, "net.x").state == "learning"


def test_app_imports_placement_once_on_first_start(tmp_path):
    from app.main import create_app

    db = tmp_path / "k.sqlite"
    app = create_app(db_path=db)
    with app.state.db() as s:
        assert s.get(Mastery, "web.react").state == "learning"
        assert s.get(Mastery, "sec.crypto_basics").state == "tested_out"
    with transaction(app.state.db) as s:
        s.get(Mastery, "web.react").state = "practiced"
    # A restart must not re-import over the owner's progress.
    app2 = create_app(db_path=db)
    with app2.state.db() as s:
        assert s.get(Mastery, "web.react").state == "practiced"


def test_migration_0002_allows_quiz_source_and_keeps_rows(tmp_path):
    """Upgrade an existing 0001 database: rows survive the table rebuild, and 'quiz' is allowed."""
    from alembic import command
    from alembic.config import Config

    from app.db.session import MIGRATIONS_DIR

    db = tmp_path / "k.sqlite"
    factory = init_db(db)
    engine = factory.kw["bind"]
    cfg = Config()
    cfg.set_main_option("script_location", str(MIGRATIONS_DIR))
    with engine.begin() as conn:
        cfg.attributes["connection"] = conn
        command.downgrade(cfg, "0001")
    with transaction(factory) as s:
        s.add(Mastery(topic_id="net.x", state="learning", confidence=0.2, source="placement"))
    factory = init_db(db)  # upgrades back to the latest
    with transaction(factory) as s:
        assert s.get(Mastery, "net.x").state == "learning"
        s.add(Mastery(topic_id="net.y", state="tested_out", confidence=0.8, source="quiz"))
    try:
        with transaction(factory) as s:
            s.add(Mastery(topic_id="net.z", state="learning", confidence=0.2, source="hacker"))
    except Exception as exc:
        assert "CHECK constraint failed" in str(exc)
    else:
        raise AssertionError("unknown source should still be refused")
