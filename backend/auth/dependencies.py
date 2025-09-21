# backend/auth/dependencies.py

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from db.session import get_db
from auth.auth import decode_access_token
from models.user import User
from models.student import Student

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # Ensure token is for a user (role not set or is 'admin'/'user')
    if payload.get("role") == "student":
        raise HTTPException(status_code=401, detail="Token is not a user token")
    user = db.query(User).filter(User.id == payload.get("sub")).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

def get_current_admin(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return user

def get_current_student(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if payload.get("role") != "student":
        raise HTTPException(status_code=403, detail="Student token required")
    student = db.query(Student).filter(Student.id == payload.get("sub")).first()
    if not student:
        raise HTTPException(status_code=401, detail="Student not found")
    return student

def get_current_principal(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    """Return the authenticated principal which can be a User (admin/user) or a Student based on JWT 'role'."""
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    role = payload.get("role")
    sub = payload.get("sub")
    if role == "student":
        principal = db.query(Student).filter(Student.id == sub).first()
        if not principal:
            raise HTTPException(status_code=401, detail="Student not found")
        return principal
    else:
        principal = db.query(User).filter(User.id == sub).first()
        if not principal:
            raise HTTPException(status_code=401, detail="User not found")
        return principal
