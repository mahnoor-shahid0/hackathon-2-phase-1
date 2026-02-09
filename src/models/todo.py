"""
Todo model class for the In-Memory Console Todo Application.
"""

class Todo:
    """
    Represents a single todo item.

    Attributes:
        id (int): Unique identifier for the todo
        title (str): Description of the task
        is_completed (bool): Completion status (False = incomplete, True = complete)
    """

    def __init__(self, id: int, title: str, is_completed: bool = False):
        """
        Initialize a new Todo instance.

        Args:
            id: Unique identifier assigned by TodoService
            title: Task description (1-200 characters)
            is_completed: Completion status (defaults to False)
        """
        self.id = id
        self.title = title
        self.is_completed = is_completed

    def __repr__(self):
        """String representation for debugging."""
        status = "✓" if self.is_completed else "○"
        return f"Todo(id={self.id}, title='{self.title}', status={status})"
