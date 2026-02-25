""" add content column to post table

Revision ID: 2999392fdef4
Revises: 2a3d968e0cc0
Create Date: 2026-02-24 13:46:56.539539

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2999392fdef4'
down_revision: Union[str, Sequence[str], None] = '2a3d968e0cc0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('post', sa.Column('content', sa.String(), nullable= False))
    


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('post','content')
