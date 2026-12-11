from sqlalchemy import func, select
from sqlalchemy.orm import Session

from . import models, schemas


def create_project(db: Session, payload: schemas.ProjectCreate) -> models.Project:
    project = models.Project(name=payload.name, description=payload.description)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def list_projects(db: Session) -> list[models.Project]:
    statement = select(models.Project).order_by(models.Project.created_at.desc())
    return list(db.scalars(statement).all())


def get_project(db: Session, project_id: int) -> models.Project | None:
    return db.get(models.Project, project_id)


def delete_project(db: Session, project: models.Project) -> None:
    db.delete(project)
    db.commit()


def create_task(db: Session, payload: schemas.TaskCreate) -> models.Task:
    task = models.Task(
        title=payload.title,
        description=payload.description,
        status=payload.status,
        priority=payload.priority,
        project_id=payload.project_id,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(db: Session, task_id: int) -> models.Task | None:
    return db.get(models.Task, task_id)


def list_tasks(
    db: Session,
    project_id: int | None,
    status: str | None,
    priority: str | None,
    limit: int,
    offset: int,
) -> tuple[int, list[models.Task]]:
    filters = []
    if project_id is not None:
        filters.append(models.Task.project_id == project_id)
    if status is not None:
        filters.append(models.Task.status == status)
    if priority is not None:
        filters.append(models.Task.priority == priority)

    total = db.scalar(select(func.count()).select_from(models.Task).where(*filters)) or 0
    statement = (
        select(models.Task)
        .where(*filters)
        .order_by(models.Task.created_at.desc())
        .limit(limit)
        .offset(offset)
    )
    return total, list(db.scalars(statement).all())


def update_task(db: Session, task: models.Task, payload: schemas.TaskUpdate) -> models.Task:
    data = payload.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: models.Task) -> None:
    db.delete(task)
    db.commit()