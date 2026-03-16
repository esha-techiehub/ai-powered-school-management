from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str = Field(default="student", pattern="^(admin|teacher|student)$")


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    id: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[str] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Announcement(BaseModel):
    id: Optional[str] = None
    title: str
    body: str
    audience: str = "all"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    created_by: Optional[str] = None


class Period(BaseModel):
    subject: str
    teacher: str
    start_time: str
    end_time: str


class Timetable(BaseModel):
    id: Optional[str] = None
    class_name: str
    section: str
    day_of_week: str
    periods: List[Period]


class Result(BaseModel):
    id: Optional[str] = None
    student_id: str
    exam_name: str
    subject: str
    marks_obtained: float
    max_marks: float
    grade: str

