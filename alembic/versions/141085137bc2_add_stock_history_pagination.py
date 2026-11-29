"""Add stock history pagination

Revision ID: 141085137bc2
Revises: b3c20bdae1db
Create Date: 2026-11-27 22:53:45.922396

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '141085137bc2'
down_revision: Union[str, Sequence[str], None] = 'b3c20bdae1db'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_index(
        op.f('ix_stock_history_created_at'),
        'stock_history',
        ['created_at'],
        unique=False,
    )
    op.create_index(
        'ix_stock_history_product_id_created_at',
        'stock_history',
        ['product_id', 'created_at'],
        unique=False,
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(
        'ix_stock_history_product_id_created_at',
        table_name='stock_history',
    )
    op.drop_index(
        op.f('ix_stock_history_created_at'),
        table_name='stock_history',
    )