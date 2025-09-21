# backend/scripts/create_admin.py
"""
One-time script to create an admin user.
Usage:
  python -m backend.scripts.create_admin --username admin --email admin@example.com --password Admin@123

This script forces role='admin'. It will not downgrade or modify existing users.
"""
import argparse
import os
import sys

from dotenv import load_dotenv

# Ensure 'backend' package is importable when running as a module
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_ROOT = os.path.dirname(CURRENT_DIR)
sys.path.append(os.path.dirname(BACKEND_ROOT))

from sqlalchemy.orm import Session  # type: ignore
from backend.db.session import SessionLocal
from backend.models.user import User
from backend.auth.auth import get_password_hash


def ensure_admin(username: str, email: str, password: str) -> None:
    db: Session = SessionLocal()
    try:
        existing = db.query(User).filter((User.username == username) | (User.email == email)).first()
        if existing:
            print(f"User already exists: id={existing.id}, username={existing.username}, role={existing.role}")
            if existing.role != "admin":
                print("Note: Existing user is not admin. Update role manually if needed.")
            return

        hashed_pw = get_password_hash(password)
        admin = User(username=username, email=email, hashed_password=hashed_pw, role="admin")
        db.add(admin)
        db.commit()
        db.refresh(admin)
        print(f"Admin created: id={admin.id}, username={admin.username}, email={admin.email}, role={admin.role}")
    finally:
        db.close()


def main():
    load_dotenv()  # load DATABASE_URL, etc.

    parser = argparse.ArgumentParser(description="Create an admin user")
    parser.add_argument("--username", required=True)
    parser.add_argument("--email", required=True)
    parser.add_argument("--password", required=True)
    args = parser.parse_args()

    ensure_admin(args.username, args.email, args.password)


if __name__ == "__main__":
    main()
