# Phase-1 Todo Application: Implementation Plan

## 1. High-Level Architecture

The application will follow a simple, three-layer architecture to ensure a clean separation of concerns, as mandated by the project constitution. All data will be stored in-memory and will not persist across application runs.

- **Presentation Layer (`main.py`):** Handles all user interaction (CLI menu, input/output). It is the entry point of the application. It knows nothing about how data is stored, only how to talk to the service layer.
- **Service Layer / Business Logic (`services.py`):** Contains the core application logic. It orchestrates operations, enforces business rules (e.g., a task title cannot be empty), and coordinates between the presentation and data layers.
- **Data Access Layer (`storage.py` & `models.py`):** Responsible for the data structures and in-memory storage.
    - `models.py`: Defines the `Task` data model.
    - `storage.py`: Manages the list of tasks (add, retrieve, delete).

## 2. Module Responsibilities

- **`src/models.py`**:
    - Defines the `Task` class with attributes: `id`, `title`, `description`, `completed`.
    - Enforces the domain rule that a `title` cannot be empty upon creation.

- **`src/storage.py`**:
    - Manages a private list of `Task` objects.
    - Handles the auto-incrementing and assignment of unique `id`s for new tasks.
    - Provides functions to:
        - `add_task(task)`: Add a new task object to the list.
        - `get_task_by_id(task_id)`: Retrieve a single task.
        - `get_all_tasks()`: Retrieve all tasks.
        - `delete_task(task_id)`: Remove a task from the list.

- **`src/services.py`**:
    - Acts as a facade for the presentation layer.
    - Implements the main features:
        - `add_task(title, description)`: Creates a `Task` object and passes it to storage.
        - `update_task(...)`: Retrieves a task and modifies its attributes.
        - `mark_task_complete/incomplete(...)`: Changes the `completed` status of a task.
        - `delete_task(...)`: Instructs storage to delete a task.
        - `get_all_tasks()`: Fetches all tasks for display.

- **`src/main.py`**:
    - Contains the main application loop.
    - Displays a menu of options to the user.
    - Prompts for user input.
    - Calls the appropriate functions in the `services` module based on user choice.
    - Formats and prints output to the console.

## 3. Execution Flow

1.  The user starts the application by running `python -m src.main`.
2.  `main.py` enters a `while` loop, displaying the main menu.
3.  The user selects an option (e.g., '2' for Add Task).
4.  `main.py` calls the corresponding UI function (e.g., `add_task_ui()`).
5.  The UI function gathers input from the user (title, description).
6.  The UI function calls the relevant function in `services.py` (e.g., `services.add_task(...)`).
7.  `services.py` executes the business logic, creating a `Task` object and calling `storage.py` to persist it in the in-memory list.
8.  Control returns to `main.py`, which prints a success/error message.
9.  The menu is displayed again.
