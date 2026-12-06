from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import date
from typing import List, Optional

# --- Схемы пользователей ---
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str = "client"

class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    role: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# --- Схемы тренировок ---
class WorkoutSetCreate(BaseModel):
    exercise_name: str
    weight: float
    reps: int
    set_index: int

class WorkoutCreate(BaseModel):
    date: date
    type: str
    notes: Optional[str] = None
    rpe: Optional[int] = None
    sets: Optional[List[WorkoutSetCreate]] = []

class WorkoutSetResponse(BaseModel):
    id: UUID
    exercise_name: str
    weight: float
    reps: int
    set_index: int
    class Config:
        from_attributes = True

class WorkoutResponse(BaseModel):
    id: UUID
    date: date
    type: str
    notes: Optional[str]
    rpe: Optional[int]
    sets: List[WorkoutSetResponse] = []
    class Config:
        from_attributes = True