"""Create Posts Table

Revision ID: 2a3d968e0cc0
Revises: 
Create Date: 2026-02-24 13:25:46.415550

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2a3d968e0cc0'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('post', sa.Column("id",sa.Integer(),nullable= False, primary_key= True),
                    sa.Column("title", sa.String(), nullable= False))
    


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('post')
