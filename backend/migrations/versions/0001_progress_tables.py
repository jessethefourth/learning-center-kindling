"""progress tables: mastery, activity, settings

A migration is a numbered, one-way recipe for changing the database's shape. The database
remembers which ones it has had (in a small `alembic_version` table), so each runs exactly once.

Revision ID: 0001
Revises:
Create Date: 2026-12-10
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

STATES = "'unknown', 'learning', 'practiced', 'mastered', 'tested_out'"
SOURCES = "'aplus_baseline', 'placement', 'override', 'manual'"
KINDS = "'lesson', 'quiz', 'review', 'apply', 'placement', 'manual', 'session'"


def upgrade() -> None:
    op.create_table(
        "mastery",
        sa.Column("topic_id", sa.String(72), primary_key=True),
        sa.Column("state", sa.String(16), nullable=False),
        sa.Column("confidence", sa.Float, nullable=False),
        sa.Column("source", sa.String(16), nullable=False),
        sa.Column("updated_at", sa.DateTime, nullable=False),
        sa.CheckConstraint(f"state IN ({STATES})", name="ck_mastery_state"),
        sa.CheckConstraint(f"source IN ({SOURCES})", name="ck_mastery_source"),
        sa.CheckConstraint("confidence >= 0 AND confidence <= 1", name="ck_mastery_confidence"),
    )
    op.create_table(
        "activity",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("topic_id", sa.String(72), nullable=False, index=True),
        sa.Column("kind", sa.String(16), nullable=False),
        sa.Column("minutes", sa.Integer),
        sa.Column("score", sa.Float),
        sa.Column("rating", sa.Integer),
        sa.Column("note", sa.Text),
        sa.Column("created_at", sa.DateTime, nullable=False, index=True),
        sa.CheckConstraint(f"kind IN ({KINDS})", name="ck_activity_kind"),
        sa.CheckConstraint(
            "minutes IS NULL OR (minutes >= 0 AND minutes <= 1440)", name="ck_minutes"
        ),
        sa.CheckConstraint("score IS NULL OR (score >= 0 AND score <= 1)", name="ck_score"),
        sa.CheckConstraint("rating IS NULL OR (rating >= 1 AND rating <= 5)", name="ck_rating"),
    )
    op.create_table(
        "settings",
        sa.Column("key", sa.String(64), primary_key=True),
        sa.Column("value", sa.JSON, nullable=False),
    )


def downgrade() -> None:
    op.drop_table("settings")
    op.drop_table("activity")
    op.drop_table("mastery")
