# umer_phase1_todoapp

A simple yet elegant command-line (CLI) To-Do application built with Python. This project provides a clean and interactive way to manage your daily tasks directly from the terminal.

## ✨ Features

- **View Tasks:** Display all your tasks in a clean, organized table.
- **Add Tasks:** Quickly add new tasks with a title and description.
- **Update Tasks:** Modify the title and description of existing tasks.
- **Delete Tasks:** Remove tasks you no longer need.
- **Mark Status:** Mark tasks as "Complete" or "Incomplete".
- **Interactive UI:** User-friendly prompts for a smooth experience.
- **Rich Visuals:** Uses the `rich` library for beautiful tables, panels, and colored text.

## 🚀 Tech Stack

- **Language:** Python
- **CLI Interaction:** `questionary`
- **CLI Visuals:** `rich`

## 🏗️ Architecture

The application is built using a clean, 3-layer architecture to separate concerns:

- **Presentation Layer (`main.py`):** Handles all user interaction, from displaying menus to gathering input.
- **Service Layer (`services.py`):** Contains the core application logic and business rules.
- **Data Access Layer (`storage.py` & `models.py`):** Manages the in-memory data storage and data structures. For this phase, tasks are not persisted and will be lost when the application closes.

## 🏃‍♀️ How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Muhammadumerakmal/umer_phase1_todoapp.git
    cd umer_phase1_todoapp
    ```

2.  **Install dependencies:**
    *(Assuming you have Python and pip installed)*
    ```bash
    pip install rich questionary
    ```

3.  **Run the application:**
    ```bash
    python -m src.main
    ```
