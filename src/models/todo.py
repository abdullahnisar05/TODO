'''
TodoTask model representing a single todo item
'''

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TodoTask:
    """
    Represents a single todo task with properties and state.

    Attributes:
        id: Unique identifier for the task
        description: The task description
        completed: Boolean indicating if the task is completed
        created_at: Timestamp when task was created
        title: The title of the task (extracted from description if not provided)
    """
    id: int
    description: str
    completed: bool = False
    created_at: datetime = None
    title: str = ""

    def __post_init__(self):
        """Initialize the created_at field and title if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if not self.title:
            # Extract a title from the description (first few words or first sentence)
            desc = self.description.strip()
            if desc:
                # Split on common sentence endings or take first 30 chars
                parts = desc.split('.')
                if len(parts[0]) <= 30:
                    self.title = parts[0].strip()
                else:
                    self.title = desc[:30].strip() + "..."

    def __str__(self) -> str:
        """String representation of the task."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.title} - {self.description} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    def validate(self) -> bool:
        """
        Validate the task data.

        Returns:
            True if the task is valid, False otherwise
        """
        if not self.description or not self.description.strip():
            return False
        if len(self.description) > 500:
            return False
        return True