from sqlalchemy.orm import Session
from app.models.user import User
from app.models.task import Task, TaskStatus
from app.core.security import get_password_hash
from app.core.config import settings


def init_db(db: Session) -> None:
    """Initialize database with initial user and seed data."""
    
    # Check if initial user exists
    user = db.query(User).filter(User.email == settings.INITIAL_USER_EMAIL).first()
    
    if not user:
        # Create initial user
        user = User(
            email=settings.INITIAL_USER_EMAIL,
            hashed_password=get_password_hash(settings.INITIAL_USER_PASSWORD)
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        print(f"✅ Initial user created: {user.email}")
    
    # Seed tasks (optional)
    task_count = db.query(Task).count()
    if task_count == 0:
        seed_tasks = [
            Task(
                title="Complete API documentation",
                description="Write comprehensive API documentation for all endpoints",
                status=TaskStatus.IN_PROGRESS
            ),
            Task(
                title="Setup CI/CD pipeline",
                description="Configure GitHub Actions for automated testing and deployment",
                status=TaskStatus.PENDING
            ),
            Task(
                title="Review code quality",
                description="Run linters and fix code quality issues",
                status=TaskStatus.DONE
            ),
            Task(
                title="Write unit tests",
                description="Achieve 80% code coverage with unit tests",
                status=TaskStatus.PENDING
            ),
        ]
        
        for task in seed_tasks:
            db.add(task)
        
        db.commit()
        print(f"✅ Seeded {len(seed_tasks)} tasks")
    
    print("✅ Database initialization completed")