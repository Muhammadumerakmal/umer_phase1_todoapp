# src/models.py
from typing import Optional

class Task:
    """Represents a single task in the to-do list."""
    def __init__(self, title: str, description: str, completed: bool = False, id: Optional[int] = None):
        if not title or not title.strip():
            raise ValueError("Title cannot be empty.")
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed

        def __repr__(self):

            return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"

    