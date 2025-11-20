"""add roles table and role_id in users

Revision ID: add_roles_role_id
Revises: cae47f6799b0
Create Date: 2025-11-19 20:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'add_roles_role_id'
down_revision: Union[str, Sequence[str], None] = 'cae47f6799b0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Create roles table
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=255), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('name')
    )
    op.create_index('ix_roles_id', 'roles', ['id'], unique=False)
    
    # Insert default roles
    op.execute("""
        INSERT INTO roles (name, description) VALUES
        ('admin', 'Administrator with full access to all modules'),
        ('hr', 'Human Resources role - access to HR modules only'),
        ('manager', 'Manager role - access to manager modules only'),
        ('accounts', 'Accounts role - access to accounts modules only'),
        ('user', 'Regular user role - limited access')
        ON CONFLICT (name) DO NOTHING
    """)
    
    # Add role_id column to users table
    op.add_column('users', sa.Column('role_id', sa.Integer(), nullable=True))
    
    # Migrate existing role enum data to role_id (if role column exists)
    # This handles the case where users table has an old 'role' enum column
    try:
        op.execute("""
            UPDATE users 
            SET role_id = (SELECT id FROM roles WHERE LOWER(roles.name) = LOWER(users.role::text))
            WHERE users.role IS NOT NULL AND users.role_id IS NULL
        """)
    except Exception:
        # If role column doesn't exist or migration fails, continue
        pass
    
    # Create foreign key constraint
    op.create_foreign_key('fk_users_role_id', 'users', 'roles', ['role_id'], ['id'])
    
    # Drop the old role enum column if it exists
    try:
        op.drop_column('users', 'role')
    except Exception:
        # If column doesn't exist, that's fine
        pass


def downgrade() -> None:
    """Downgrade schema."""
    # Add back the old role enum column (as string for simplicity)
    op.add_column('users', sa.Column('role', sa.String(), nullable=True))
    
    # Migrate role_id back to role (if needed)
    try:
        op.execute("""
            UPDATE users 
            SET role = (SELECT name FROM roles WHERE roles.id = users.role_id)
            WHERE users.role_id IS NOT NULL
        """)
    except Exception:
        pass
    
    # Remove foreign key and column from users
    op.drop_constraint('fk_users_role_id', 'users', type_='foreignkey')
    op.drop_column('users', 'role_id')
    
    # Drop roles table
    op.drop_index('ix_roles_id', table_name='roles')
    op.drop_table('roles')

