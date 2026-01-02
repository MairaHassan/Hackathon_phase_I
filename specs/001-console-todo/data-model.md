# Data Model: In-Memory Python Console Todo Application

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task
- **description** (str): The task description/title
- **completed** (bool): Whether the task is completed or not

### Validations
- ID must be a positive integer
- Description must be a non-empty string
- Completed status is a boolean value (True/False)

### State Transitions
- **Pending** → **Completed**: When user marks task as complete
- **Completed** → **Pending**: When user updates task status back to pending (optional)

## TaskList Collection

### Attributes
- **tasks** (list): Collection of Task objects
- **next_id** (int): Counter for generating unique IDs for new tasks

### Operations
- **add_task(description)**: Creates new task with unique ID and pending status
- **get_all_tasks()**: Returns all tasks in the collection
- **get_task_by_id(task_id)**: Returns specific task by ID
- **update_task(task_id, new_description)**: Updates task description
- **mark_complete(task_id)**: Sets task status to completed
- **mark_pending(task_id)**: Sets task status to pending (optional)
- **delete_task(task_id)**: Removes task from collection
- **count()**: Returns number of tasks in collection
- **count_completed()**: Returns number of completed tasks
- **count_pending()**: Returns number of pending tasks

### Validation Rules
- Task ID must exist in collection before performing operations
- Task description cannot be empty
- Task ID must be positive integer
- Attempting to operate on non-existent task should raise appropriate error

## Relationships
- TaskList contains multiple Task entities
- Each Task belongs to one TaskList (in this simple implementation)