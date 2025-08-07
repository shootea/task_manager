from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime 
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50),unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    tasks_assigned = relationship("Task", back_populates="assigned_to_user", foreign_keys="Task.assigned_to")
    tasks_created = relationship("Task", back_populates="assigned_by_user", foreign_keys="Task.assigned_by")

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(500))
    status = Column(Integer, default=1)  # 1 = Open, 2 = In Progress, 3 = Done, 4 = Overdue
    priority = Column(Integer, nullable=False)
    due_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    assigned_by = Column(Integer, ForeignKey("users.id"))
    assigned_to = Column(Integer, ForeignKey("users.id"))

    assigned_by_user = relationship("User", foreign_keys=[assigned_by], back_populates="tasks_created")
    assigned_to_user = relationship("User", foreign_keys=[assigned_to], back_populates="tasks_assigned")