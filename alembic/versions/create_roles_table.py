from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'create_roles_table'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer, primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(255), unique=True, nullable=False),
        sa.Column('description', sa.String(255))
    )

def downgrade():
    op.drop_table('roles')
