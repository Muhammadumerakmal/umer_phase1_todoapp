# src/services.py

from . import storage
from .models import Task
from typing import List, Optional

def add_task(title: str, description: str) -> Task:
    """
    Creates and adds a new task.
    Raises ValueError if title is empty.
    """
    task = Task(title=title, description=description) # ValueError can be raised here
    return storage.add_task(task)

def get_all_tasks() -> List[Task]:
    """Returns all tasks."""
    return storage.get_all_tasks()

def get_task(task_id: int) -> Optional[Task]:
    """Retrieves a single task by ID."""
    return storage.get_task_by_id(task_id)

def update_task(task_id: int, title: str, description: str) -> Optional[Task]:
    """
    Updates a task's title and description.
    Title cannot be updated to be empty.
    """
    task = get_task(task_id)
    if task:
        if not title or not title.strip():
            raise ValueError("Title cannot be empty.")
        task.title = title
        task.description = description
    return task

def mark_task_complete(task_id: int) -> Optional[Task]:
    """Marks a task as complete."""
    task = get_task(task_id)
    if task:
        task.completed = True
    return task

def mark_task_incomplete(task_id: int) -> Optional[Task]:
    """Marks a task as incomplete."""
    task = get_task(task_id)
    if task:
        task.completed = False
    return task

def delete_task(task_id: int) -> bool:
    """Deletes a task."""
    return storage.delete_task(task_id)
