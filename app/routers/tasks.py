from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas, crud, auth
from ..database import get_db

router = APIRouter()


@router.post("/tasks", response_model=schemas.TaskOut)
def create_task(
    task_data: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    try:
        return crud.create_task(db, task_data, current_user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))



@router.get("/tasks", response_model=schemas.PaginatedTasks)
def list_tasks(
    page: int = 1,
    page_size: int = 10,
    status: Optional[int] = None,
    sort_by: Optional[str] = Query("due_date", enum=["due_date", "priority", "created_at"]),
    sort_order: Optional[str] = Query("asc", enum=["asc", "desc"]),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    skip = (page - 1) * page_size

    query = db.query(models.Task).filter(
        (models.Task.assigned_by == current_user.id) |
        (models.Task.assigned_to == current_user.id)
    )

    if status is not None:
        query = query.filter(models.Task.status == status)

    sort_column = getattr(models.Task, sort_by)
    if sort_order == "desc":
        sort_column = sort_column.desc()
    query = query.order_by(sort_column)

    total = query.count()
    tasks = query.offset(skip).limit(page_size).all()

    for task in tasks:
        crud.update_overdue_status(task)
    db.commit()

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "data": tasks
    }


@router.put("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(
    task_id: int,
    task_data: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.assigned_to != current_user.id and task.assigned_by != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this task")

    return crud.update_task(db, task, task_data)


@router.delete("/tasks/{task_id}", response_model=schemas.TaskOut)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    task = crud.get_task_by_id(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.assigned_by != current_user.id:
        raise HTTPException(status_code=403, detail="Only the assigner can delete this task")

    return crud.delete_task(db, task)
