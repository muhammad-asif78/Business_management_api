"""merge heads

Revision ID: c2beea46630e
Revises: f39216b6e53b, create_roles_table
Create Date: 2025-11-20 18:32:14.095706

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c2beea46630e'
down_revision: Union[str, Sequence[str], None] = ('f39216b6e53b', 'create_roles_table')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
