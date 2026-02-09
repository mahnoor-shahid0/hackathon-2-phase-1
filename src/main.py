"""
Main entry point for the In-Memory Console Todo Application.

This application provides a menu-driven CLI interface for managing todos.
All data is stored in memory and will be lost when the application exits.
"""

import sys
import io

# Configure UTF-8 encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

sys.path.insert(0, '.')

from services.todo_service import TodoService
from cli.menu import TodoMenu


def main():
    """
    Initialize the application and start the menu loop.
    """
    # Create service instance
    service = TodoService()

    # Create menu instance
    menu = TodoMenu(service)

    # Start the application
    menu.run()


if __name__ == "__main__":
    main()
