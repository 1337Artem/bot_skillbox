from pydantic import BaseModel
from datetime import datetime, date
from typing import Optional, List


class UserBase(BaseModel):
    telegram_id: str
    username: Optional[str] = None


class UserCreate(UserBase):
    password: Optional[str] = None


class UserResponse(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class HabitBase(BaseModel):
    name: str
    description: Optional[str] = None
    target_days: int = 21


class HabitCreate(HabitBase):
    user_id: int


class HabitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    target_days: Optional[int] = None
    is_active: Optional[bool] = None


class HabitResponse(HabitBase):
    id: int
    user_id: int
    is_active: bool
    completed_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class HabitLogCreate(BaseModel):
    habit_id: int
    date: date
    completed: bool = True


class HabitLogResponse(BaseModel):
    id: int
    habit_id: int
    date: date
    completed: bool

    class Config:
        from_attributes = True