from pydantic import BaseModel
from datetime import date

class AssignmentCreate(BaseModel):
    title: str
    description: str
    subject: str
    due_date: date
    status: str


class AssignmentResponse(AssignmentCreate):
    id: int

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True