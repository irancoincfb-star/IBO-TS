"""add telegram admin ui state (and its telegram_ai_sessions dependency)

Revision ID: d4e5f6a7b8c9
Revises: c3d4e5f6a7b8
Create Date: 2026-12-28 00:00:00.000000

Fills a gap in the migration chain: core.vault.models.TelegramAdminUiState
(telegram_admin_ui_state) has no revision, and its active_session_id foreign
key points at telegram_ai_sessions, which also has no revision.

Every create is guarded, so this is a no-op on databases where
metadata.create_all already built these tables.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "d4e5f6a7b8c9"
down_revision: Union[str, None] = "c3d4e5f6a7b8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    return name in sa.inspect(op.get_bind()).get_table_names()


def upgrade() -> None:
    # Dependency first: telegram_admin_ui_state.active_session_id -> telegram_ai_sessions.id
    if not _has_table("telegram_ai_sessions"):
        op.create_table(
            "telegram_ai_sessions",
            sa.Column("id", sa.String(64), primary_key=True),
            sa.Column("admin_chat_id", sa.String(64), nullable=False),
            sa.Column("title", sa.String(200), nullable=False, server_default="New Session"),
            sa.Column("status", sa.String(20), nullable=True, server_default="active"),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("last_message_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_telegram_ai_sessions_admin_chat_id", "telegram_ai_sessions", ["admin_chat_id"])
        op.create_index("ix_telegram_ai_sessions_status", "telegram_ai_sessions", ["status"])

    if not _has_table("telegram_admin_ui_state"):
        op.create_table(
            "telegram_admin_ui_state",
            sa.Column("admin_chat_id", sa.String(64), primary_key=True),
            sa.Column("mode", sa.String(32), nullable=True, server_default="menu"),
            sa.Column(
                "active_session_id",
                sa.String(64),
                sa.ForeignKey("telegram_ai_sessions.id", ondelete="SET NULL"),
                nullable=True,
            ),
            sa.Column("history_page", sa.Integer(), nullable=True, server_default="0"),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        )
        op.create_index("ix_telegram_admin_ui_state_mode", "telegram_admin_ui_state", ["mode"])


def downgrade() -> None:
    # Only drop what this revision owns. telegram_ai_sessions is left in place:
    # it holds chat history and may have been created by create_all.
    if _has_table("telegram_admin_ui_state"):
        op.drop_index("ix_telegram_admin_ui_state_mode", table_name="telegram_admin_ui_state")
        op.drop_table("telegram_admin_ui_state")

