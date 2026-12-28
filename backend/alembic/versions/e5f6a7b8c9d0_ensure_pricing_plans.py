"""ensure pricing_plans exists

Revision ID: e5f6a7b8c9d0
Revises: d4e5f6a7b8c9
Create Date: 2026-12-28 00:00:01.000000

pricing_plans is already created by the initial schema revision (890d8cdbbd6b).
This revision only guarantees the table with the same columns as
core.vault.models.PricingPlan on databases that reached head without it.
It is a no-op wherever the table already exists.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "e5f6a7b8c9d0"
down_revision: Union[str, None] = "d4e5f6a7b8c9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(name: str) -> bool:
    return name in sa.inspect(op.get_bind()).get_table_names()


def upgrade() -> None:
    if _has_table("pricing_plans"):
        return
    op.create_table(
        "pricing_plans",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("code", sa.String(length=20), nullable=False),
        sa.Column("title_fa", sa.String(length=100), nullable=False),
        sa.Column("duration_days", sa.Integer(), nullable=False),
        sa.Column("base_price_toman", sa.Integer(), nullable=False),
        sa.Column("base_price_usdt", sa.Integer(), nullable=False),
        sa.Column("bot_addon_price_toman", sa.Integer(), nullable=False),
        sa.Column("bot_addon_price_usdt", sa.Integer(), nullable=False),
        sa.Column("discount_label", sa.String(length=50), nullable=True),
        sa.Column("is_popular", sa.Boolean(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("code"),
    )


def downgrade() -> None:
    # Intentionally a no-op: pricing_plans is owned by the initial schema
    # revision, and dropping it would destroy live pricing data.
    pass

