"""add engineer account fields to users

Revision ID: 0001_add_engineer_account_fields
Revises: None
Create Date: 2026-10-14 14:38:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0001_add_engineer_account_fields'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add username, must_change_password, and temp_password_expires_at to users table."""
    op.add_column(
        'users',
        sa.Column('username', sa.String(length=100), nullable=True)
    )
    op.create_index(
        'ix_users_username',
        'users',
        ['username'],
        unique=True
    )
    op.add_column(
        'users',
        sa.Column(
            'must_change_password',
            sa.Boolean(),
            server_default=sa.text('false'),
            nullable=False
        )
    )
    op.add_column(
        'users',
        sa.Column('temp_password_expires_at', sa.DateTime(), nullable=True)
    )


def downgrade() -> None:
    """Remove engineer account fields from users table."""
    op.drop_column('users', 'temp_password_expires_at')
    op.drop_column('users', 'must_change_password')
    op.drop_index('ix_users_username', table_name='users')
    op.drop_column('users', 'username')
