# Data Model: Todo In-Memory Python Console App

## Entity Definitions

### TodoTask

**Description**: Represents a single todo task with properties and state

**Fields**:
- `id`: integer, unique identifier (auto-incremented)
- `description`: string (max 500 characters), the task description
- `completed`: boolean, completion status (default: False)
- `created_at`: datetime, timestamp when task was created

**Validation Rules**:
- `id` must be unique within the session
- `description` must not be empty or only whitespace
- `completed` is a boolean value (True/False)
- `created_at` is automatically set when task is created

**State Transitions**:
- `incomplete` → `completed`: When user marks task as complete
- `completed` → `incomplete`: When user unmarks task as complete (if supported)

## Data Relationships

- No complex relationships needed for this simple todo application
- All tasks are stored in a single in-memory list/dictionary structure

## Data Lifecycle

- Tasks are created during the session and exist only in memory
- No persistence across sessions (as per constraints)
- Tasks can be added, updated, viewed, marked complete, or deleted during the session
- All data is lost when the application terminates