"""create roles table safely

Revision ID: a9a85cc0c70c
Revises: 28b0cc6d0720
Create Date: 2025-11-20 18:35:23.617189

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a9a85cc0c70c'
down_revision: Union[str, Sequence[str], None] = '28b0cc6d0720'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
