# backend/services/student_service.py

from sqlalchemy.orm import Session
from models.student import Student

def create_student(db: Session, name: str, department: str, email: str, hashed_password: str):
    student = Student(name=name, department=department, email=email, hashed_password=hashed_password)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def create_student_with_id(db: Session, id: int, name: str, department: str, email: str, hashed_password: str):
    """
    Create a student with an explicit primary key ID if it does not already exist.
    Returns the created student, or None if the ID already exists.
    """
    existing = db.query(Student).filter(Student.id == id).first()
    if existing:
        return None
    student = Student(id=id, name=name, department=department, email=email, hashed_password=hashed_password)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def update_student(db: Session, student_id: int, field: str, new_value: str):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return None
    setattr(student, field, new_value)
    db.commit()
    db.refresh(student)
    return student

def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return False
    db.delete(student)
    db.commit()
    return True

def list_students(db: Session):
    return db.query(Student).all()
