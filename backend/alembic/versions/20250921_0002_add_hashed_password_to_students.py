"""
Add hashed_password column to students

Revision ID: 0002_add_student_password
Revises: 0001_initial
Create Date: 2025-09-21 20:05:00
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0002_add_student_password'
down_revision = '0001_initial'
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.add_column('students', sa.Column('hashed_password', sa.String(), nullable=True))
    # If needed, set a default for existing rows (optional). After backfilling, enforce non-null.
    op.execute("UPDATE students SET hashed_password = 'TEMP' WHERE hashed_password IS NULL")
    op.alter_column('students', 'hashed_password', existing_type=sa.String(), nullable=False)


def downgrade() -> None:
    op.drop_column('students', 'hashed_password')
