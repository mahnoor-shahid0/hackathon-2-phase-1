"""
TodoService - Business logic and in-memory storage for todos.
"""

from typing import Dict, List, Tuple, Optional
from models.todo import Todo


class TodoService:
    """
    Service layer for managing todos in memory.

    Provides CRUD operations with validation and error handling.
    All data is stored in memory and lost on application exit.
    """

    def __init__(self):
        """Initialize empty todo storage and ID counter."""
        self._todos: Dict[int, Todo] = {}
        self._next_id: int = 1

    def _validate_title(self, title: str) -> Tuple[bool, str]:
        """
        Validate todo title.

        Args:
            title: The title to validate

        Returns:
            Tuple of (is_valid, error_message)
            - (True, "") if valid
            - (False, error_message) if invalid
        """
        if not title or not title.strip():
            return False, "Title cannot be empty."

        if len(title) > 200:
            return False, "Title must be 200 characters or less."

        return True, ""

    def _validate_id(self, todo_id: int) -> Tuple[bool, str]:
        """
        Validate that a todo ID exists in storage.

        Args:
            todo_id: The ID to validate

        Returns:
            Tuple of (is_valid, error_message)
            - (True, "") if valid
            - (False, error_message) if invalid
        """
        if todo_id not in self._todos:
            return False, f"Todo with ID {todo_id} not found."

        return True, ""

    def add_todo(self, title: str) -> Tuple[bool, str, Optional[Todo]]:
        """
        Create a new todo.

        Args:
            title: The todo title

        Returns:
            Tuple of (success, message, todo)
            - (True, success_message, todo) if created
            - (False, error_message, None) if validation failed
        """
        # Validate title
        is_valid, error_msg = self._validate_title(title)
        if not is_valid:
            return False, error_msg, None

        # Create todo
        todo = Todo(id=self._next_id, title=title.strip(), is_completed=False)
        self._todos[self._next_id] = todo

        # Increment ID counter
        todo_id = self._next_id
        self._next_id += 1

        return True, f"Todo created successfully! (ID: {todo_id})", todo

    def get_all_todos(self) -> List[Todo]:
        """
        Get all todos sorted by ID.

        Returns:
            List of todos sorted by ID (ascending)
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        """
        Get a single todo by ID.

        Args:
            todo_id: The todo ID

        Returns:
            Todo if found, None otherwise
        """
        return self._todos.get(todo_id)

    def update_todo(self, todo_id: int, new_title: str) -> Tuple[bool, str, Optional[Todo]]:
        """
        Update a todo's title.

        Args:
            todo_id: The ID of the todo to update
            new_title: The new title

        Returns:
            Tuple of (success, message, todo)
            - (True, success_message, todo) if updated
            - (False, error_message, None) if validation failed
        """
        # Validate ID
        is_valid, error_msg = self._validate_id(todo_id)
        if not is_valid:
            return False, error_msg, None

        # Validate new title
        is_valid, error_msg = self._validate_title(new_title)
        if not is_valid:
            return False, error_msg, None

        # Update title
        todo = self._todos[todo_id]
        todo.title = new_title.strip()

        return True, "Todo updated successfully!", todo

    def delete_todo(self, todo_id: int) -> Tuple[bool, str]:
        """
        Delete a todo.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            Tuple of (success, message)
            - (True, success_message) if deleted
            - (False, error_message) if validation failed
        """
        # Validate ID
        is_valid, error_msg = self._validate_id(todo_id)
        if not is_valid:
            return False, error_msg

        # Delete todo
        del self._todos[todo_id]

        return True, "Todo deleted successfully!"

    def mark_complete(self, todo_id: int) -> Tuple[bool, str, Optional[Todo]]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            Tuple of (success, message, todo)
            - (True, success_message, todo) if marked
            - (False, error_message, None) if validation failed
        """
        # Validate ID
        is_valid, error_msg = self._validate_id(todo_id)
        if not is_valid:
            return False, error_msg, None

        # Mark complete
        todo = self._todos[todo_id]
        todo.is_completed = True

        return True, "Todo marked as complete!", todo

    def mark_incomplete(self, todo_id: int) -> Tuple[bool, str, Optional[Todo]]:
        """
        Mark a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark incomplete

        Returns:
            Tuple of (success, message, todo)
            - (True, success_message, todo) if marked
            - (False, error_message, None) if validation failed
        """
        # Validate ID
        is_valid, error_msg = self._validate_id(todo_id)
        if not is_valid:
            return False, error_msg, None

        # Mark incomplete
        todo = self._todos[todo_id]
        todo.is_completed = False

        return True, "Todo marked as incomplete!", todo
