# src/storage.py
from .models import Task
from typing import List, Optional

_tasks: List[Task] = []
_next_id = 1

def get_all_tasks() -> List[Task]:
    """Returns all tasks."""
    return _tasks

def get_task_by_id(task_id: int) -> Optional[Task]:
    """Finds a task by its ID."""
    for task in _tasks:
        if task.id == task_id:
            return task
    return None

def add_task(task: Task) -> Task:
    """Adds a new task to the storage, assigning an ID."""
    global _next_id
    task.id = _next_id
    _tasks.append(task)
    _next_id += 1
    return task

def delete_task(task_id: int) -> bool:
    """Deletes a task by its ID."""
    task = get_task_by_id(task_id)
    if task:
        _tasks.remove(task)
        return True
    return False
