'''
CLI interface for the todo application
'''

from typing import Optional
import sys
import os
# Add the project root to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.services.todo_service import TodoService


class TodoCLI:
    """
    Command-line interface for the todo application.
    Handles user input and displays output.
    """

    def __init__(self, service: TodoService):
        """
        Initialize the CLI with a TodoService.

        Args:
            service: The TodoService to use for operations
        """
        self.service = service

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("TODO APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Complete/Incomplete")
        print("5. Delete Task")
        print("6. View Completed Tasks")
        print("7. View Pending Tasks")
        print("8. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """
        Get user choice from the menu.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-8): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting application...")
            return "8"  # Return exit choice

    def add_task(self):
        """Handle adding a new task."""
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("Error: Task description cannot be empty.")
                return

            if len(description) > 500:
                print("Error: Task description is too long (max 500 characters).")
                return

            # Ask for title separately
            title = input("Enter task title (optional, will be extracted from description if not provided): ").strip()

            task = self.service.add_task(description, title)
            if task:
                print(f"Task added successfully with ID: {task.id}")
            else:
                print("Error: Failed to add task. Please check the description.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def view_tasks(self, tasks=None):
        """
        Handle viewing tasks.

        Args:
            tasks: Optional list of tasks to display (if None, displays all tasks)
        """
        try:
            if tasks is None:
                tasks = self.service.get_all_tasks()

            if not tasks:
                print("No tasks yet. Use 'add' to create one!")
                return

            print(f"\n{'ID':<4} | {'Status':<8} | {'Title':<24} | {'Description'}")
            print("-" * 70)
            for task in tasks:
                status = "[X]" if task.completed else "[ ]"
                title = task.title[:21] + "..." if len(task.title) > 24 else task.title
                description = task.description[:30] + "..." if len(task.description) > 30 else task.description
                print(f"{task.id:<4} | {status:<8} | {title:<24} | {description}")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred while viewing tasks: {str(e)}")

    def update_task(self):
        """Handle updating a task."""
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
            return

        try:
            task = self.service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            new_description = input(f"Enter new description (current: {task.description}): ").strip()
            if not new_description:
                print("Error: Task description cannot be empty.")
                return

            if len(new_description) > 500:
                print("Error: Task description is too long (max 500 characters).")
                return

            # Ask for new title
            new_title = input(f"Enter new title (current: {task.title}): ").strip()

            # Update the task description and title
            success = self.service.update_task(task_id, new_description, new_title)
            if success:
                print("Task updated successfully.")
            else:
                print("Error: Failed to update task.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def mark_complete(self):
        """Handle marking a task as complete or incomplete."""
        try:
            task_id = int(input("Enter task ID to mark: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
            return

        try:
            task = self.service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            current_status = "completed" if task.completed else "pending"
            target_status = input(f"Mark task as complete/incomplete (current: {current_status}) [c/i]: ").strip().lower()

            if target_status in ['c', 'complete', '']:
                success = self.service.mark_complete(task_id, True)
                if success:
                    print("Task marked as complete.")
                else:
                    print("Error: Failed to mark task as complete.")
            elif target_status in ['i', 'incomplete']:
                success = self.service.mark_complete(task_id, False)
                if success:
                    print("Task marked as incomplete.")
                else:
                    print("Error: Failed to mark task as incomplete.")
            else:
                print("Invalid input. Use 'c' for complete or 'i' for incomplete.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def delete_task(self):
        """Handle deleting a task."""
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
            return

        try:
            task = self.service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            confirm = input(f"Are you sure you want to delete task '{task.description}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                success = self.service.delete_task(task_id)
                if success:
                    print("Task deleted successfully.")
                else:
                    print("Error: Failed to delete task.")
            else:
                print("Task deletion cancelled.")
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def view_completed_tasks(self):
        """Handle viewing completed tasks."""
        try:
            completed_tasks = self.service.get_completed_tasks()
            print("\nCOMPLETED TASKS:")
            self.view_tasks(completed_tasks)
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def view_pending_tasks(self):
        """Handle viewing pending tasks."""
        try:
            pending_tasks = self.service.get_pending_tasks()
            print("\nPENDING TASKS:")
            self.view_tasks(pending_tasks)
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo Application!")
        while True:
            try:
                self.display_menu()
                choice = self.get_user_choice()

                if choice == "1":
                    self.add_task()
                elif choice == "2":
                    print("\nALL TASKS:")
                    self.view_tasks()
                elif choice == "3":
                    self.update_task()
                elif choice == "4":
                    self.mark_complete()
                elif choice == "5":
                    self.delete_task()
                elif choice == "6":
                    self.view_completed_tasks()
                elif choice == "7":
                    self.view_pending_tasks()
                elif choice == "8":
                    print("Thank you for using the Todo Application. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1-8.")

                # Pause to let user see the result before showing the menu again
                try:
                    input("\nPress Enter to continue...")
                except (EOFError, KeyboardInterrupt):
                    print("\n\nExiting application...")
                    break
            except (EOFError, KeyboardInterrupt):
                print("\n\nExiting application...")
                break
            except Exception as e:
                print(f"An unexpected error occurred in the main loop: {str(e)}")
                try:
                    input("\nPress Enter to continue...")
                except (EOFError, KeyboardInterrupt):
                    print("\n\nExiting application...")
                    break