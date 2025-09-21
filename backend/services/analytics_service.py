# backend/services/analytics_service.py

from sqlalchemy.orm import Session
from sqlalchemy import func
from models.student import Student

def get_total_students(db: Session):
    return db.query(func.count(Student.id)).scalar() or 0

def get_students_by_department(db: Session):
    rows = db.query(Student.department, func.count(Student.id)).group_by(Student.department).all()
    return [{"department": dept, "count": count} for dept, count in rows]

def get_recent_students(db: Session, limit: int = 5):
    rows = db.query(Student).order_by(Student.id.desc()).limit(limit).all()
    return rows

def get_active_students_last_7_days(db: Session):
    # Placeholder: currently no activity log, so just return 0
    return 0
