# backend/agent/tools.py

from agents import function_tool

from services.student_service import (
    create_student,
    create_student_with_id,
    get_student as svc_get_student,
    update_student as svc_update_student,
    delete_student as svc_delete_student,
    list_students as svc_list_students,
)
from services.analytics_service import (
    get_total_students as svc_total_students,
    get_students_by_department as svc_students_by_dept,
    get_recent_students as svc_recent_students,
    get_active_students_last_7_days as svc_active_7_days,
)
from services.notification_service import send_email as svc_send_email  # avoid name clash
from db.session import SessionLocal
from config import settings
from rag.index import query_index
from auth.auth import get_password_hash

@function_tool
def tool_create_student(name: str, department: str, email: str, password: str) -> dict:
    """Create a new student with name, department, email, and password"""
    db = SessionLocal()
    try:
        hashed = get_password_hash(password)
        student = create_student(db, name, department, email, hashed)
        return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
    finally:
        db.close()

@function_tool
def tool_get_student(student_id: int) -> dict:
    """Get a student by its ID"""
    db = SessionLocal()
    try:
        student = svc_get_student(db, student_id)
        if student:
            return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def tool_update_student(student_id: int, field: str, new_value: str) -> dict:
    """Update a student's field (name, department, email) by ID"""
    db = SessionLocal()
    try:
        student = svc_update_student(db, student_id, field, new_value)
        if student:
            return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def tool_delete_student(student_id: int) -> dict:
    """Delete a student by ID"""
    db = SessionLocal()
    try:
        success = svc_delete_student(db, student_id)
        if success:
            return {"message": "Student deleted successfully"}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def tool_list_students() -> list[dict]:
    """List all students"""
    db = SessionLocal()
    try:
        students = svc_list_students(db)
        return [
            {"id": s.id, "name": s.name, "department": s.department, "email": s.email}
            for s in students
        ]
    finally:
        db.close()

@function_tool
def tool_get_total_students() -> int:
    """Get total number of students"""
    db = SessionLocal()
    try:
        return svc_total_students(db)
    finally:
        db.close()

@function_tool
def tool_students_by_department() -> list[dict]:
    """Get students count grouped by department"""
    db = SessionLocal()
    try:
        return svc_students_by_dept(db)
    finally:
        db.close()

@function_tool
def tool_recent_students(limit: int = 5) -> list[dict]:
    """Get most recently onboarded students (limit)"""
    db = SessionLocal()
    try:
        recent = svc_recent_students(db, limit)
        return [
            {"id": s.id, "name": s.name, "department": s.department, "email": s.email}
            for s in recent
        ]
    finally:
        db.close()

@function_tool
def tool_active_students_last_7_days() -> int:
    """Get number of active students in last 7 days (mock currently)"""
    db = SessionLocal()
    try:
        return svc_active_7_days(db)
    finally:
        db.close()

# 👇 Existing generic email tool kept for backward-compat (not in spec)
@function_tool
def tool_send_email(to_email: str, subject: str, body: str) -> dict:
    """Send an email notification to a student by email (generic)."""
    success = svc_send_email(to_email, subject, body)
    if success:
        return {"status": "sent", "to": to_email}
    return {"status": "failed", "to": to_email}

# ===== Spec-aligned wrappers (Hackathon naming) =====

@function_tool
def add_student(name: str, id: int, department: str, email: str, password: str) -> dict:
    """Add a student with explicit id (name, id, department, email, password)."""
    db = SessionLocal()
    try:
        hashed = get_password_hash(password)
        student = create_student_with_id(db, id=id, name=name, department=department, email=email, hashed_password=hashed)
        if not student:
            return {"error": "Student with this ID already exists"}
        return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
    finally:
        db.close()

@function_tool
def get_student(id: int) -> dict:
    """Get a student by id."""
    db = SessionLocal()
    try:
        student = svc_get_student(db, id)
        if student:
            return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def update_student(id: int, field: str, new_value: str) -> dict:
    """Update a student's field (name, department, email) by id."""
    db = SessionLocal()
    try:
        student = svc_update_student(db, id, field, new_value)
        if student:
            return {"id": student.id, "name": student.name, "department": student.department, "email": student.email}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def delete_student(id: int) -> dict:
    """Delete a student by id."""
    db = SessionLocal()
    try:
        success = svc_delete_student(db, id)
        if success:
            return {"message": "Student deleted successfully"}
        return {"error": "Student not found"}
    finally:
        db.close()

@function_tool
def list_students() -> list[dict]:
    """List all students."""
    db = SessionLocal()
    try:
        students = svc_list_students(db)
        return [
            {"id": s.id, "name": s.name, "department": s.department, "email": s.email}
            for s in students
        ]
    finally:
        db.close()

@function_tool
def get_total_students() -> int:
    """Get total number of students."""
    db = SessionLocal()
    try:
        return svc_total_students(db)
    finally:
        db.close()

@function_tool
def get_students_by_department() -> list[dict]:
    """Get students count grouped by department."""
    db = SessionLocal()
    try:
        return svc_students_by_dept(db)
    finally:
        db.close()

@function_tool
def get_recent_onboarded_students(limit: int = 5) -> list[dict]:
    """Get most recently onboarded students (limit)."""
    db = SessionLocal()
    try:
        recent = svc_recent_students(db, limit)
        return [
            {"id": s.id, "name": s.name, "department": s.department, "email": s.email}
            for s in recent
        ]
    finally:
        db.close()

@function_tool
def get_active_students_last_7_days() -> int:
    """Get number of active students in last 7 days (mock if no activity log)."""
    db = SessionLocal()
    try:
        return svc_active_7_days(db)
    finally:
        db.close()

# Optional FAQ tools (static/simple responses for now)
@function_tool
def get_cafeteria_timings() -> dict:
    """Get cafeteria timings (static)."""
    return {"weekday": "8:00 AM - 8:00 PM", "weekend": "9:00 AM - 6:00 PM"}

@function_tool
def get_library_hours() -> dict:
    """Get library hours (static)."""
    return {"weekday": "9:00 AM - 9:00 PM", "weekend": "10:00 AM - 5:00 PM"}

@function_tool
def get_event_schedule() -> list[dict]:
    """Get upcoming events (static placeholder)."""
    return [
        {"title": "Orientation", "date": "2025-10-01", "location": "Main Hall"},
        {"title": "Tech Talk", "date": "2025-10-05", "location": "Auditorium"},
    ]

@function_tool
def send_email(student_id: int, message: str) -> dict:
    """Send an email to a student by id with a simple message (subject fixed)."""
    db = SessionLocal()
    try:
        student = svc_get_student(db, student_id)
        if not student:
            return {"status": "failed", "error": "Student not found"}
        ok = svc_send_email(student.email, "Notification", message)
        return {"status": "sent" if ok else "failed", "to": student.email}
    finally:
        db.close()

# ===== RAG / Retrieval tools =====

@function_tool
def search_smit_knowledge(query: str, top_k: int = 5) -> dict:
    """
    Retrieve top-k SMIT knowledge chunks relevant to the query.
    Uses a Chroma vector index stored under CHROMA_DIR.
    Returns a structure with 'matches' (list of {text, metadata, score}).
    """
    results = query_index(query=query, persist_dir=settings.CHROMA_DIR, top_k=top_k)
    return {"matches": results}
