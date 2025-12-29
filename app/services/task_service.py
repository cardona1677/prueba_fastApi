from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Optional
from math import ceil
from app.models.task import Task, TaskStatus
from app.schemas.task import TaskCreate, TaskUpdate, TaskListResponse, TaskResponse
from app.core.exceptions import NotFoundException


class TaskService:
    @staticmethod
    def create_task(db: Session, task_data: TaskCreate) -> Task:
        """Create a new task."""
        task = Task(**task_data.model_dump())
        db.add(task)
        db.commit()
        db.refresh(task)
        return task
    
    @staticmethod
    def get_task(db: Session, task_id: int) -> Task:
        """Get a task by ID."""
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise NotFoundException(detail=f"Task with id {task_id} not found")
        return task
    
    @staticmethod
    def get_tasks(
        db: Session,
        page: int = 1,
        page_size: int = 10,
        status: Optional[TaskStatus] = None
    ) -> TaskListResponse:
        """Get paginated list of tasks with optional status filter."""
        query = db.query(Task)
        
        if status:
            query = query.filter(Task.status == status)
        
        # Get total count
        total = query.count()
        
        # Calculate pagination
        total_pages = ceil(total / page_size) if total > 0 else 1
        offset = (page - 1) * page_size
        
        # Get paginated results
        tasks = query.order_by(Task.created_at.desc()).offset(offset).limit(page_size).all()
        
        return TaskListResponse(
            items=[TaskResponse.model_validate(task) for task in tasks],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages
        )
    
    @staticmethod
    def update_task(db: Session, task_id: int, task_data: TaskUpdate) -> Task:
        """Update a task."""
        task = TaskService.get_task(db, task_id)
        
        update_data = task_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        
        db.commit()
        db.refresh(task)
        return task
    
    @staticmethod
    def delete_task(db: Session, task_id: int) -> None:
        """Delete a task."""
        task = TaskService.get_task(db, task_id)
        db.delete(task)
        db.commit()