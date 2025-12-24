""" prompt
/sp.constitution

Project: Phase-1 In-Memory Todo Console Application

Core Principles:
- Follow spec-driven development strictly
- No implementation without approved specification
- In-memory storage only (no files, no database)
- Write simple, readable, maintainable Python code

Domain Rules:
- Task entity with: id, title, description, completed
- id is unique and auto-incremented
- title cannot be empty
- completed defaults to false

Technical Constraints:
- Python 3.13+
- Console application only
- No external frameworks

Quality Standards:
- Follow Single Responsibility Principle
- Explicit error handling
- Clear user feedback for every action


/sp.specification

Spec Name: Todo Core (Phase-1)
Level: Basic
Type: In-Memory Console Application

Objective:
Build a command-line todo application storing tasks in memory.

Features:
- Add Task
- View Tasks
- Update Task
- Delete Task
- Mark Task Complete / Incomplete

Task Model:
- id: integer
- title: string
- description: string
- completed: boolean

Behavior Rules:
- Tasks exist only during program execution
- Tasks are stored in memory
- Tasks are referenced by ID

Constraints:
- Title cannot be empty
- Operations on invalid IDs must fail safely

Out of Scope:
- Persistence
- Authentication
- GUI / Web Interface


/sp.plan

Input:
- constitution.md
- specs/todo.spec.md

Goal:
Plan Phase-1 Todo implementation.

Produce:
- High-level architecture
- Module responsibilities
- Execution flow of the application

Constraints:
- Clean separation of concerns
- In-memory data only
- Console-based interaction

Do not generate code yet


/sp.tasks

Input:
- specs/todo.spec.md
- Implementation plan

Break project into actionable development tasks.

Each task includes:
- Task name
- Description
- Related feature
- Expected output file

Scope:
- Domain model
- In-memory storage
- Business logic
- CLI interaction


/sp.implement

Input:
- constitution.md
- specs/todo.spec.md
- Planned tasks

Implement Phase-1 Todo application.

Requirements:
- Python 3.13+
- In-memory storage
- Console-based menu
- Implement all 5 basic features (Add, View, Update, Delete, Toggle Complete)

Output files:
- src/models.py
- src/storage.py
- src/services.py
- src/main.py

Follow clean code principles
"""
