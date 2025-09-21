# backend/schemas/analytics.py

from pydantic import BaseModel, EmailStr
from typing import List

class DepartmentCount(BaseModel):
    department: str
    count: int

class RecentStudent(BaseModel):
    id: int
    name: str
    email: EmailStr
    department: str

    class Config:
        from_attributes = True

class AnalyticsResponse(BaseModel):
    total_students: int
    students_by_department: List[DepartmentCount]
    recent_onboarded: List[RecentStudent]
    active_students_last_7_days: int
