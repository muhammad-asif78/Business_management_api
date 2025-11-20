"""remove pdf_url from users

Revision ID: remove_pdf_url
Revises: add_roles_role_id
Create Date: 2025-11-19 21:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'remove_pdf_url'
down_revision: Union[str, Sequence[str], None] = 'add_roles_role_id'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Remove pdf_url column from users table
    op.drop_column('users', 'pdf_url')


def downgrade() -> None:
    """Downgrade schema."""
    # Add pdf_url column back (if needed for rollback)
    op.add_column('users', sa.Column('pdf_url', sa.String(), nullable=True))

