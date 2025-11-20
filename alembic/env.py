"""create roles table and link to users safely

Revision ID: 29b0cc6d0720
Revises: c2beea46630e
Create Date: 2025-11-20

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from sqlalchemy import String, Integer

# revision identifiers, used by Alembic.
revision = '29b0cc6d0720'
down_revision = 'c2beea46630e'
branch_labels = None
depends_on = None


def upgrade():
    # -----------------------
    # Create Roles Table
    # -----------------------
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer, primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(length=255), nullable=False, unique=True),
        sa.Column('description', sa.String(length=255), nullable=True),
    )

    # Optional: insert default roles
    roles_table = table(
        'roles',
        column('name', String),
        column('description', String)
    )
    op.bulk_insert(
        roles_table,
        [
            {'name': 'Admin', 'description': 'Administrator role'},
            {'name': 'User', 'description': 'Regular user role'},
            {'name': 'Manager', 'description': 'Manager role'},
        ]
    )

    # -----------------------
    # Add username column safely
    # -----------------------
    op.add_column('users', sa.Column('username', sa.String(length=255), nullable=True))

    # Fill existing users with a default username if null
    users_table = table('users', column('username', String))
    op.execute(users_table.update().values(username='default_user'))

    # Make the column NOT NULL now
    op.alter_column('users', 'username', nullable=False)

    # -----------------------
    # Add role_id column safely
    # -----------------------
    op.add_column('users', sa.Column('role_id', sa.Integer, nullable=True))

    # Optional: assign a default role to existing users (e.g., User role)
    op.execute("UPDATE users SET role_id = 2 WHERE role_id IS NULL")  # assuming 'User' role has id=2

    # Add foreign key constraint
    op.create_foreign_key(
        'fk_users_role_id_roles',
        source_table='users',
        referent_table='roles',
        local_cols=['role_id'],
        remote_cols=['id'],
        ondelete='SET NULL'
    )

    # Make role_id NOT NULL if you want, otherwise keep nullable
    op.alter_column('users', 'role_id', nullable=False)


def downgrade():
    # Drop foreign key first
    op.drop_constraint('fk_users_role_id_roles', 'users', type_='foreignkey')

    # Drop role_id and username columns
    op.drop_column('users', 'role_id')
    op.drop_column('users', 'username')

    # Drop roles table
    op.drop_table('roles')
