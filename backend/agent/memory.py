# backend/agent/memory.py

from agents.extensions.memory.sqlalchemy_session import SQLAlchemySession
import os
from pathlib import Path

def create_session(user_id: str):
    """
    Create or get a SQLAlchemySession for this user.
    Permanent fix: use a local file-based async SQLite database to avoid
    any asyncpg/SSL configuration issues.
    """
    # File-based async SQLite (no external services required)
    data_dir = Path(os.path.dirname(__file__)).parent / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    sqlite_path = data_dir / "agent_memory.db"
    sqlite_url = f"sqlite+aiosqlite:///{sqlite_path.as_posix()}"

    return SQLAlchemySession.from_url(
        url=sqlite_url,
        session_id=str(user_id),
        create_tables=True,
    )
