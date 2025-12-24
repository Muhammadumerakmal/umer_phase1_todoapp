# Phase-1 Todo Application: Development Tasks

This document breaks down the implementation of the Todo application into discrete, actionable tasks.

### Task 1: Domain Model Definition
- **Name:** Create Task Model
- **Description:** Define the `Task` class which represents a single todo item. It must include `id`, `title`, `description`, and `completed` fields. The constructor should enforce the rule that `title` cannot be empty.
- **Related Feature:** Core
- **Output File:** `src/models.py`

### Task 2: In-Memory Storage
- **Name:** Implement In-Memory Task Storage
- **Description:** Create a module to manage tasks in a list. It will be responsible for adding tasks, retrieving them by ID, getting all of them, and deleting them. This module will also handle the assignment of unique, auto-incrementing IDs.
- **Related Feature:** Core, Add Task, View Tasks, Delete Task
- **Output File:** `src/storage.py`

### Task 3: Business Logic Service
- **Name:** Implement Task Service Layer
- **Description:** Create the business logic layer that orchestrates all operations. This includes creating tasks, updating them, marking them complete/incomplete, and deleting them by coordinating with the storage module.
- **Related Feature:** Add, View, Update, Delete, Mark Complete/Incomplete
- **Output File:** `src/services.py`

### Task 4: Command-Line Interface (CLI)
- **Name:** Build Console UI
- **Description:** Implement the main application entry point. This includes a menu loop to allow users to interact with the application. It will contain UI functions for each feature (adding, viewing, updating, etc.) that will call the service layer.
- **Related Feature:** Add, View, Update, Delete, Mark Complete/Incomplete
- **Output File:** `src/main.py`
