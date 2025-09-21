# backend/routes/analytics.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from db.session import get_db
from models.student import Student
from schemas.analytics import (
    AnalyticsResponse,
    DepartmentCount,
    RecentStudent,
)
from auth.dependencies import get_current_user, get_current_admin

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/", response_model=AnalyticsResponse)
def get_analytics(db: Session = Depends(get_db), user=Depends(get_current_admin)):
    total_students = db.query(func.count(Student.id)).scalar()

    students_by_dept = (
        db.query(Student.department, func.count(Student.id))
        .group_by(Student.department)
        .all()
    )
    dept_counts = [DepartmentCount(department=dept, count=count) for dept, count in students_by_dept]

    recent_students = (
        db.query(Student)
        .order_by(Student.id.desc())  # simple approximation: newest by ID
        .limit(5)
        .all()
    )
    recent_list = [
        RecentStudent(id=s.id, name=s.name, email=s.email, department=s.department)
        for s in recent_students
    ]

    # Mock active students last 7 days (no activity log yet)
    active_last_7_days = 0

    return AnalyticsResponse(
        total_students=total_students,
        students_by_department=dept_counts,
        recent_onboarded=recent_list,
        active_students_last_7_days=active_last_7_days,
    )
