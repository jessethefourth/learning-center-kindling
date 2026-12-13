"""outside-course lesson ticks and your own phrase cards

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-13
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0004"
down_revision: str | None = "0003"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "course_lesson",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("course_id", sa.String(72), nullable=False, index=True),
        sa.Column("lesson", sa.Integer, nullable=False),
        sa.Column("wave", sa.String(8), nullable=False),
        sa.Column("done_at", sa.DateTime, nullable=False),
        sa.UniqueConstraint("course_id", "lesson", "wave", name="uq_course_lesson"),
        sa.CheckConstraint("wave IN ('passive', 'active')", name="ck_course_wave"),
        sa.CheckConstraint("lesson >= 1 AND lesson <= 500", name="ck_course_lesson"),
    )
    op.create_table(
        "phrase_card",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("front", sa.String(200), nullable=False),
        sa.Column("back", sa.String(200), nullable=False),
        sa.Column("note", sa.String(500), nullable=True),
        sa.Column("source", sa.String(60), nullable=True),
        sa.Column("fsrs_state", sa.JSON, nullable=False),
        sa.Column("due_at", sa.DateTime, nullable=False, index=True),
        sa.Column("created_at", sa.DateTime, nullable=False),
        sa.CheckConstraint("length(front) BETWEEN 1 AND 200", name="ck_phrase_front"),
        sa.CheckConstraint("length(back) BETWEEN 1 AND 200", name="ck_phrase_back"),
    )


def downgrade() -> None:
    op.drop_table("phrase_card")
    op.drop_table("course_lesson")
