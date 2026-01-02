# Todo In-Memory Console Application

A simple in-memory todo console application built with Python. This application allows users to manage their tasks through a command-line interface without any persistent storage - all tasks exist only in memory during the session.

## Features

- Add new todo tasks
- View all tasks
- Update existing tasks
- Mark tasks as complete/incomplete
- Delete tasks
- View completed tasks separately
- View pending tasks separately

## Requirements

- Python 3.13 or higher
- UV package manager (optional, for virtual environment management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```

   Or install using pip directly:
   ```bash
   pip install -e .
   ```

## Usage

Run the application with:
```bash
python src/main.py
```

Or if installed as a package:
```bash
todo-app
```

## How to Use

1. Launch the application
2. Choose from the menu options:
   - 1: Add Task - Add a new todo task
   - 2: View Tasks - See all tasks with their status
   - 3: Update Task - Modify an existing task's description
   - 4: Mark Complete/Incomplete - Toggle task completion status
   - 5: Delete Task - Remove a task from the list
   - 6: View Completed Tasks - See only completed tasks
   - 7: View Pending Tasks - See only pending tasks
   - 8: Exit - Quit the application

## Architecture

The application follows a modular design:

- `src/models/todo.py` - Contains the TodoTask data model
- `src/services/todo_service.py` - Business logic for task management
- `src/cli/todo_cli.py` - Command-line interface
- `src/main.py` - Application entry point

## Design Principles

- **In-Memory Storage**: Tasks exist only in memory during the session
- **Clean Architecture**: Separation of concerns between models, services, and UI
- **Error Handling**: Comprehensive error handling throughout the application
- **User-Friendly**: Clear prompts and error messages

## Development

This project was created using Spec-Kit Plus methodology with spec-driven development.

## License

MIT License - see the LICENSE file for details.