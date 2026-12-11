"""review cards, and `quiz` as a mastery source

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-10
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0002"
down_revision: str | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

OLD_SOURCES = "'aplus_baseline', 'placement', 'override', 'manual'"
NEW_SOURCES = "'aplus_baseline', 'placement', 'override', 'manual', 'quiz'"


def _set_sources(sources: str) -> None:
    # SQLite can't edit a CHECK rule in place. "Batch mode" copies the table with the new rule,
    # moves the rows across, and swaps it in, inside the migration's transaction.
    with op.batch_alter_table("mastery") as batch:
        batch.drop_constraint("ck_mastery_source", type_="check")
        batch.create_check_constraint("ck_mastery_source", f"source IN ({sources})")


def upgrade() -> None:
    op.create_table(
        "review_card",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("topic_id", sa.String(72), nullable=False),
        sa.Column("question_id", sa.String(40), nullable=False),
        sa.Column("fsrs_state", sa.JSON, nullable=False),
        sa.Column("due_at", sa.DateTime, nullable=False, index=True),
        sa.Column("created_at", sa.DateTime, nullable=False),
        sa.UniqueConstraint("topic_id", "question_id", name="uq_card_question"),
    )
    _set_sources(NEW_SOURCES)


def downgrade() -> None:
    op.execute("DELETE FROM mastery WHERE source = 'quiz'")
    _set_sources(OLD_SOURCES)
    op.drop_table("review_card")
