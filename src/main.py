# src/main.py

from . import services
from .models import Task
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
import questionary

console = Console()

def display_tasks_table():
    """Displays tasks in a visually appealing table."""
    tasks = services.get_all_tasks()
    if not tasks:
        console.print(Panel("No tasks yet.", title="[bold yellow]Your Tasks[/bold yellow]", border_style="yellow"))
        return

    table = Table(title="[bold green]Your Tasks[/bold green]")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Title", style="magenta")
    table.add_column("Description", style="white")
    table.add_column("Status", justify="right")

    for task in tasks:
        status = "[bold green]Completed[/bold green]" if task.completed else "[bold yellow]Incomplete[/bold yellow]"
        table.add_row(str(task.id), task.title, task.description, status)

    console.print(table)

def add_task_ui():
    """UI for adding a new task using questionary."""
    console.print(Panel("Add New Task", border_style="green", title="[bold green]Add Task[/bold green]"))
    title = questionary.text("What is the title of the task?").ask()
    if not title or not title.strip():
        console.print("[bold red]Task title cannot be empty.[/bold red]")
        return
        
    description = questionary.text("What is the description?").ask()
    try:
        services.add_task(title, description)
        console.print("[bold green]Task added successfully![/bold green]")
    except ValueError as e:
        console.print(f"[bold red]Error: {e}[/bold red]")

def update_task_ui():
    """UI for updating a task."""
    console.print(Panel("Update Task", border_style="yellow", title="[bold yellow]Update Task[/bold yellow]"))
    tasks = services.get_all_tasks()
    if not tasks:
        console.print("[yellow]No tasks to update.[/yellow]")
        return
        
    task_choices = [f"#{task.id}: {task.title}" for task in tasks]
    selected_task_str = questionary.select("Which task to update?", choices=task_choices).ask()
    
    if not selected_task_str:
        return

    task_id = int(selected_task_str.split(':')[0][1:])
    task = services.get_task(task_id)

    if not task:
        console.print("[bold red]Task not found.[/bold red]")
        return

    console.print(f"Updating task #{task.id}. Press Enter to keep current value.")
    new_title = questionary.text(f"New Title [{task.title}]:", default=task.title).ask()
    new_description = questionary.text(f"New Description [{task.description}]:", default=task.description).ask()

    try:
        services.update_task(task_id, new_title, new_description)
        console.print("[bold green]Task updated successfully![/bold green]")
    except ValueError as e:
        console.print(f"[bold red]Error: {e}[/bold red]")

def delete_task_ui():
    """UI for deleting a task."""
    console.print(Panel("Delete Task", border_style="red", title="[bold red]Delete Task[/bold red]"))
    tasks = services.get_all_tasks()
    if not tasks:
        console.print("[yellow]No tasks to delete.[/yellow]")
        return
        
    task_choices = [f"#{task.id}: {task.title}" for task in tasks]
    selected_task_str = questionary.select("Which task to delete?", choices=task_choices).ask()

    if not selected_task_str:
        return
        
    task_id = int(selected_task_str.split(':')[0][1:])
    
    confirmed = questionary.confirm(f"Are you sure you want to delete task #{task_id}?").ask()
    if confirmed:
        if services.delete_task(task_id):
            console.print("[bold green]Task deleted successfully.[/bold green]")
        else:
            console.print("[bold red]Task not found.[/bold red]")
    else:
        console.print("Deletion cancelled.")

def mark_task_ui():
    """UI for marking task status."""
    console.print(Panel("Mark Task Status", border_style="cyan", title="[bold cyan]Mark Task Status[/bold cyan]"))
    tasks = services.get_all_tasks()
    if not tasks:
        console.print("[yellow]No tasks to mark.[/yellow]")
        return
        
    task_choices = [f"#{task.id}: {task.title}" for task in tasks]
    selected_task_str = questionary.select("Which task to mark?", choices=task_choices).ask()

    if not selected_task_str:
        return
        
    task_id = int(selected_task_str.split(':')[0][1:])

    status_choice = questionary.select(
        "Mark as:",
        choices=["Complete", "Incomplete"]
    ).ask()

    if status_choice == "Complete":
        services.mark_task_complete(task_id)
        console.print("[bold green]Task marked as complete.[/bold green]")
    elif status_choice == "Incomplete":
        services.mark_task_incomplete(task_id)
        console.print("[bold yellow]Task marked as incomplete.[/bold yellow]")


def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        console.rule("\n[bold blue]To-Do List Main Menu[/bold blue]")
        choice = questionary.select(
            "What would you like to do?",
            choices=[
                "View Tasks",
                "Add Task",
                "Update Task",
                "Delete Task",
                "Mark Task Status",
                "Exit"
            ]
        ).ask()

        if choice == "View Tasks":
            display_tasks_table()
        elif choice == "Add Task":
            add_task_ui()
        elif choice == "Update Task":
            update_task_ui()
        elif choice == "Delete Task":
            delete_task_ui()
        elif choice == "Mark Task Status":
            mark_task_ui()
        elif choice == "Exit" or choice is None:
            console.print("[bold blue]Goodbye![/bold blue]")
            break

if __name__ == "__main__":
    main_menu()