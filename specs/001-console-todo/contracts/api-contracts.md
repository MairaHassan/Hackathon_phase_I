# API Contracts: In-Memory Python Console Todo Application

## Core Operations

### Add Task
- **Operation**: Create a new task
- **Input**: Task description (string)
- **Output**: Task object with ID, description, and completion status
- **Validation**: Description must not be empty
- **Error cases**: Empty description raises validation error

### View All Tasks
- **Operation**: Retrieve all tasks
- **Input**: None
- **Output**: List of task objects
- **Validation**: None
- **Error cases**: None (returns empty list if no tasks)

### Update Task
- **Operation**: Modify task description
- **Input**: Task ID (int), new description (string)
- **Output**: Updated task object
- **Validation**: Task ID must exist, description must not be empty
- **Error cases**: Task ID not found, empty description

### Delete Task
- **Operation**: Remove task from collection
- **Input**: Task ID (int)
- **Output**: Success confirmation
- **Validation**: Task ID must exist
- **Error cases**: Task ID not found

### Mark Task Complete
- **Operation**: Update task completion status to True
- **Input**: Task ID (int)
- **Output**: Updated task object
- **Validation**: Task ID must exist
- **Error cases**: Task ID not found

### Mark Task Pending
- **Operation**: Update task completion status to False
- **Input**: Task ID (int)
- **Output**: Updated task object
- **Validation**: Task ID must exist
- **Error cases**: Task ID not found

## Error Handling

### Common Error Types
- **NotFoundError**: Task ID does not exist in collection
- **ValidationError**: Input validation fails (e.g., empty description)
- **TypeError**: Wrong input type provided

### Error Format
- All errors return a clear error message to the console
- Error messages are user-friendly and suggest corrective action