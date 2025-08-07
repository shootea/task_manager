from sqlalchemy.orm import Session
from datetime import datetime
from . import models, utils
from fastapi import HTTPException

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or not utils.verify_password(password, user.password):
        return None
    return user

def create_task(db: Session, task_data, current_user):
    if task_data.assigned_to == current_user.id:
        raise HTTPException(status_code=400, detail="You cannot assign a task to yourself")

    assignee = db.query(models.User).filter(models.User.id == task_data.assigned_to).first()
    if not assignee:
        raise HTTPException(status_code=400, detail="Assigned user not found")

    task = models.Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        due_date=task_data.due_date,
        assigned_by=current_user.id,
        assigned_to=task_data.assigned_to
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def update_overdue_status(task):
    if task.status != 3 and task.due_date < datetime.utcnow():
        task.status = 4


def get_task_by_id(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()


def update_task(db: Session, task, task_data):
    task.title = task_data.title
    task.description = task_data.description
    task.status = task_data.status
    task.priority = task_data.priority
    task.due_date = task_data.due_date
    task.assigned_to = task_data.assigned_to
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task):
    db.delete(task)
    db.commit()
    return task
