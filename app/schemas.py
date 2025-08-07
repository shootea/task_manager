from pydantic import BaseModel, Field, validator
from datetime import datetime, timezone
from typing import Optional, List

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str 

class TaskBase(BaseModel):
    title: str
    description: Optional[str]
    status: Optional[int] = Field(1, ge=1, le=4)
    priority: int = Field(..., ge=1, le=2)
    due_date: datetime

    @validator("title")
    def no_blank_title(cls, v):
        if not v.strip():
            raise ValueError("Title cannot be empty or blank")
        return v

class TaskCreate(TaskBase):
    assigned_to: int

    @validator("due_date")
    def due_date_cannot_be_past(cls, v: datetime):
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        now = datetime.now(timezone)
        # Adding 30 sec grace window
        if v < datetime.now(timezone.utc):
            raise ValueError("Due date cannot be in the past")
        return v

class TaskUpdate(TaskBase):
    @validator("due_date")
    def due_date_cannot_be_past(cls, v: datetime):
        if v.tzinfo is None:
            v = v.replace(tzinfo=timezone.utc)
        if v < datetime.now(timezone.utc):
            raise ValueError("Due date cannot be in the past")
        return v

class TaskOut(TaskBase):
    id: int
    created_at: datetime
    assigned_by: int
    assigned_to: int

    class Config:
        from_attributes = True

class PaginatedTasks(BaseModel):
    total: int
    page: int
    page_size: int
    data: List[TaskOut]
