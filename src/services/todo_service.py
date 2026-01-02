'''
TodoService for managing todo tasks in memory
'''

from typing import List, Optional
from src.models.todo import TodoTask


class TodoService:
    """
    Service class for managing todo tasks in memory.
    Provides methods for all basic CRUD operations.
    """

    def __init__(self):
        """Initialize the service with an empty task list and ID counter."""
        self._tasks: List[TodoTask] = []
        self._next_id = 1

    def add_task(self, description: str, title: str = "") -> Optional[TodoTask]:
        """
        Add a new task to the list.

        Args:
            description: The task description
            title: The task title (optional, will be extracted from description if not provided)

        Returns:
            The created TodoTask if successful, None if invalid description
        """
        # Validate the description
        if not description or not description.strip():
            return None
        if len(description) > 500:
            return None

        # Create the task
        task = TodoTask(
            id=self._next_id,
            description=description.strip(),
            title=title.strip() if title else ""
        )

        # Add to the list and increment ID
        self._tasks.append(task)
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Get all tasks in the list.

        Returns:
            List of all TodoTask objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The TodoTask if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str, new_title: str = "") -> bool:
        """
        Update the description and title of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task
            new_title: The new title for the task (optional)

        Returns:
            True if the task was updated, False if task not found or invalid description
        """
        # Validate the new description
        if not new_description or not new_description.strip():
            return False
        if len(new_description) > 500:
            return False

        # Find and update the task
        for task in self._tasks:
            if task.id == task_id:
                task.description = new_description.strip()
                if new_title:
                    task.title = new_title.strip()
                return True
        return False

    def mark_complete(self, task_id: int, completed: bool = True) -> bool:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id: The ID of the task to update
            completed: Whether the task is completed (default True)

        Returns:
            True if the task was updated, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = completed
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the list.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if task not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def get_completed_tasks(self) -> List[TodoTask]:
        """
        Get all completed tasks.

        Returns:
            List of completed TodoTask objects
        """
        return [task for task in self._tasks if task.completed]

    def get_pending_tasks(self) -> List[TodoTask]:
        """
        Get all pending (not completed) tasks.

        Returns:
            List of pending TodoTask objects
        """
        return [task for task in self._tasks if not task.completed]