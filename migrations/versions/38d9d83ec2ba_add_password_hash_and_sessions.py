"""add password hash and sessions

Revision ID: 38d9d83ec2ba
Revises: 37c52ff7c673
Create Date: 2026-12-07 18:09:08.346348

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '38d9d83ec2ba'
down_revision: Union[str, Sequence[str], None] = '37c52ff7c673'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('sessions',
    sa.Column('token', sa.String(length=64), nullable=False),
    sa.Column('user_id', sa.Integer(), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
    sa.PrimaryKeyConstraint('token')
    )
    op.add_column('users', sa.Column('password_hash', sa.String(length=255), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'password_hash')
    op.drop_table('sessions')
