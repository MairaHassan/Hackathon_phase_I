"""
Console interface and main application loop for the In-Memory Python Console Todo Application.

This module implements the CLI interface that allows users to interact with the todo application
through a menu-driven console interface.
"""

from src.services.todo_service import TodoService


def display_menu():
    """Display the main menu of available actions."""
    print("\n" + "="*40)
    print("         TODO APPLICATION")
    print("="*40)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")
    print("-"*40)


def get_user_choice() -> str:
    """
    Get user choice from the menu.

    Returns:
        str: The user's menu choice
    """
    try:
        choice = input("Enter your choice (1-6): ").strip()
        return choice
    except (EOFError, KeyboardInterrupt):
        print("\nExiting application...")
        return "6"  # Return exit choice


def add_task_interface(todo_service: TodoService):
    """
    Interface for adding a new task.

    Args:
        todo_service (TodoService): The todo service instance
    """
    print("\n--- Add New Task ---")
    try:
        description = input("Enter task description: ").strip()
        if not description:
            print("Error: Task description cannot be empty.")
            return

        task = todo_service.add_task(description)
        print(f"Task added successfully! ID: {task.id}, Description: {task.description}")
    except Exception as e:
        print(f"Error adding task: {e}")


def view_tasks_interface(todo_service: TodoService):
    """
    Interface for viewing all tasks.

    Args:
        todo_service (TodoService): The todo service instance
    """
    print("\n--- All Tasks ---")
    tasks = todo_service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "X" if task.completed else "O"
        print(f"[{status}] {task.id}. {task.description}")

    print(f"\nTotal: {len(tasks)} tasks")
    print(f"Completed: {todo_service.count_completed_tasks()}")
    print(f"Pending: {todo_service.count_pending_tasks()}")


def update_task_interface(todo_service: TodoService):
    """
    Interface for updating a task.

    Args:
        todo_service (TodoService): The todo service instance
    """
    print("\n--- Update Task ---")
    try:
        task_id_input = input("Enter task ID to update: ").strip()
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        new_description = input("Enter new task description: ").strip()
        if not new_description:
            print("Error: New description cannot be empty.")
            return

        task = todo_service.update_task(task_id, new_description)
        print(f"Task updated successfully! ID: {task.id}, Description: {task.description}")
    except Exception as e:
        print(f"Error updating task: {e}")


def delete_task_interface(todo_service: TodoService):
    """
    Interface for deleting a task.

    Args:
        todo_service (TodoService): The todo service instance
    """
    print("\n--- Delete Task ---")
    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        # Show the task before deletion for confirmation
        try:
            task = todo_service.get_task_by_id(task_id)
            print(f"Task to be deleted: [{task.id}] {task.description}")
            confirm = input("Confirm deletion (y/N): ").strip().lower()
            if confirm != 'y':
                print("Deletion cancelled.")
                return
        except Exception:
            print(f"Error: Task with ID {task_id} not found.")
            return

        todo_service.delete_task(task_id)
        print(f"Task with ID {task_id} deleted successfully!")
    except Exception as e:
        print(f"Error deleting task: {e}")


def mark_complete_interface(todo_service: TodoService):
    """
    Interface for marking a task as complete.

    Args:
        todo_service (TodoService): The todo service instance
    """
    print("\n--- Mark Task Complete ---")
    try:
        task_id_input = input("Enter task ID to mark as complete: ").strip()
        if not task_id_input:
            print("Error: Task ID cannot be empty.")
            return

        try:
            task_id = int(task_id_input)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        task = todo_service.mark_complete(task_id)
        print(f"Task marked as complete! ID: {task.id}, Description: {task.description}")
    except Exception as e:
        print(f"Error marking task as complete: {e}")


def main():
    """Main application loop."""
    print("Welcome to the In-Memory Python Console Todo Application!")
    print("This application runs entirely in memory with no persistence.")

    todo_service = TodoService()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            add_task_interface(todo_service)
        elif choice == "2":
            view_tasks_interface(todo_service)
        elif choice == "3":
            update_task_interface(todo_service)
        elif choice == "4":
            delete_task_interface(todo_service)
        elif choice == "5":
            mark_complete_interface(todo_service)
        elif choice == "6":
            print("\nThank you for using the Todo Application. Goodbye!")
            break
        else:
            print(f"\nInvalid choice: {choice}. Please enter a number between 1 and 6.")

        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()