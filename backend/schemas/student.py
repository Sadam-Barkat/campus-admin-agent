# backend/schemas/student.py

from pydantic import BaseModel, EmailStr

class StudentBase(BaseModel):
    name: str
    department: str
    email: EmailStr

class StudentCreate(StudentBase):
    password: str

class StudentUpdate(BaseModel):
    name: str | None = None
    department: str | None = None
    email: EmailStr | None = None

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True
