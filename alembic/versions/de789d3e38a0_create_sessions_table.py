"""create sessions table

Revision ID: de789d3e38a0
Revises: 3582cb754936
Create Date: 2026-02-21 18:19:35.529737

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'de789d3e38a0'
down_revision: Union[str, Sequence[str], None] = '3582cb754936'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("""
        CREATE TABLE sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT UNIQUE NOT NULL,
            user_id INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    """)

def downgrade() -> None:
    op.execute("DROP TABLE sessions")