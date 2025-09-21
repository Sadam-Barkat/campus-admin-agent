# backend/routes/students.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from db.session import get_db
from models.student import Student
from schemas.student import StudentCreate, StudentUpdate, StudentResponse
from auth.dependencies import get_current_user, get_current_admin, get_current_student
from auth.auth import get_password_hash, verify_password
from schemas.user import Token

router = APIRouter(prefix="/students", tags=["students"])

# Create student
@router.post("/", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db), user=Depends(get_current_admin)):
    new_student = Student(
        name=student.name,
        department=student.department,
        email=student.email,
        hashed_password=get_password_hash(student.password),
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

# Get student by ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# Update student
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student_update: StudentUpdate, db: Session = Depends(get_db), user=Depends(get_current_admin)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for field, value in student_update.dict(exclude_unset=True).items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return student

# Delete student
@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db), user=Depends(get_current_admin)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}

# List students (admin only)
@router.get("/", response_model=list[StudentResponse])
def list_students(db: Session = Depends(get_db), user=Depends(get_current_admin)):
    return db.query(Student).all()

# Student login
@router.post("/login", response_model=Token)
def student_login(payload: dict, db: Session = Depends(get_db)):
    email = payload.get("email")
    password = payload.get("password")
    if not email or not password:
        raise HTTPException(status_code=400, detail="Email and password are required")

    student = db.query(Student).filter(Student.email == email).first()
    if not student or not verify_password(password, student.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Reuse user JWT creation, embedding role and student id
    from auth.auth import create_access_token
    token = create_access_token({"sub": str(student.id), "role": "student"})
    return {"access_token": token, "token_type": "bearer"}

# Get current student profile
@router.get("/me", response_model=StudentResponse)
def get_me(student=Depends(get_current_student)):
    return student
