# API Contracts: Todo In-Memory Python Console App

## CLI Command Contracts

### Add Task Command
- **Input**: Task description string
- **Output**: Success confirmation with assigned task ID
- **Error Cases**: Empty description returns error message

### View Tasks Command
- **Input**: None
- **Output**: List of all tasks with ID, description, and completion status
- **Error Cases**: Empty list returns "No tasks available" message

### Update Task Command
- **Input**: Task ID and new description
- **Output**: Success confirmation
- **Error Cases**: Invalid task ID returns error message

### Mark Complete Command
- **Input**: Task ID and completion status (true/false)
- **Output**: Success confirmation
- **Error Cases**: Invalid task ID returns error message

### Delete Task Command
- **Input**: Task ID
- **Output**: Success confirmation
- **Error Cases**: Invalid task ID returns error message