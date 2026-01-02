'''
Main entry point for the Todo Application
'''

import sys
import os
# Add the project root to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.services.todo_service import TodoService
from src.cli.todo_cli import TodoCLI


def main():
    """
    Main function to run the Todo Application.
    Initializes the service and CLI, then starts the application loop.
    """
    print("Initializing Todo Application...")

    # Initialize the service and CLI
    service = TodoService()
    cli = TodoCLI(service)

    # Run the application
    cli.run()


if __name__ == "__main__":
    main()