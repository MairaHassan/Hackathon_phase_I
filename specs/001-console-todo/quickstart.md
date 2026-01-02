# Quickstart: In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13+ installed
- UV package manager (for dependency management as specified)

## Setup
1. Clone or create the project directory
2. Ensure Python 3.13+ is available in your environment
3. No additional dependencies needed (using standard library only)

## Project Structure
```
src/
├── models/
│   └── todo.py          # Task data model and TaskList collection
├── services/
│   └── todo_service.py  # Core business logic for todo operations
└── cli/
    └── main.py          # Console interface and main application loop

todo_app.py              # Main entry point
```

## Running the Application
1. Navigate to the project root directory
2. Run: `python todo_app.py`
3. The console application will start and display the main menu

## Available Commands
- **1. Add Task**: Create a new todo item
- **2. View Tasks**: Display all tasks with their status
- **3. Update Task**: Modify an existing task description
- **4. Delete Task**: Remove a task from the list
- **5. Mark Complete**: Mark a task as completed
- **6. Exit**: Quit the application

## Example Usage Flow
1. Run the application
2. Select "1. Add Task" and enter a task description
3. Select "2. View Tasks" to see your task list
4. Select "5. Mark Complete" to mark a task as done
5. Continue using other commands as needed
6. Select "6. Exit" to quit

## Development
- All data is stored in-memory only (no persistence)
- The application state is lost when the application exits
- All functionality is accessible through the console menu