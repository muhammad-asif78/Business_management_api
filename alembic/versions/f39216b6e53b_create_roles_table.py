"""create roles table

Revision ID: f39216b6e53b
Revises: remove_pdf_url
Create Date: 2025-11-20 18:25:17.578021

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f39216b6e53b'
down_revision: Union[str, Sequence[str], None] = 'remove_pdf_url'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
