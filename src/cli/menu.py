"""
CLI Menu - Console interface for the Todo Application.
"""

import sys
sys.path.insert(0, '.')

from services.todo_service import TodoService


class TodoMenu:
    """
    Console menu interface for todo operations.

    Provides a menu-driven interface for users to interact with todos.
    """

    def __init__(self, service: TodoService):
        """
        Initialize the menu with a TodoService instance.

        Args:
            service: TodoService instance for business logic
        """
        self.service = service

    def display_menu(self):
        """Display the main menu options."""
        print("\n=== Todo Application ===\n")
        print("1. Add Todo")
        print("2. View All Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Todo Complete/Incomplete")
        print("6. Exit")
        print()

    def handle_add_todo(self):
        """Handle adding a new todo."""
        title = input("Enter todo title: ")
        success, message, todo = self.service.add_todo(title)

        if success:
            print(f"✓ {message}")
        else:
            print(f"✗ Error: {message}")

    def handle_view_todos(self):
        """Handle viewing all todos."""
        todos = self.service.get_all_todos()

        print("\n=== Your Todos ===\n")

        if not todos:
            print("No todos yet. Add your first todo!")
        else:
            # Display table header
            print("ID | Status | Title")
            print("---|--------|" + "-" * 50)

            # Display todos
            for todo in todos:
                status = "✓" if todo.is_completed else "○"
                print(f"{todo.id:<2} | {status:<6} | {todo.title}")

            # Display summary
            completed = sum(1 for t in todos if t.is_completed)
            incomplete = len(todos) - completed
            print(f"\nTotal: {len(todos)} todos ({completed} completed, {incomplete} incomplete)")

    def handle_update_todo(self):
        """Handle updating a todo's title."""
        try:
            todo_id = int(input("Enter todo ID: "))
            new_title = input("Enter new title: ")

            success, message, todo = self.service.update_todo(todo_id, new_title)

            if success:
                print(f"✓ {message}")
            else:
                print(f"✗ Error: {message}")

        except ValueError:
            print("✗ Error: Please enter a valid number.")

    def handle_delete_todo(self):
        """Handle deleting a todo."""
        try:
            todo_id = int(input("Enter todo ID to delete: "))

            success, message = self.service.delete_todo(todo_id)

            if success:
                print(f"✓ {message}")
            else:
                print(f"✗ Error: {message}")

        except ValueError:
            print("✗ Error: Please enter a valid number.")

    def handle_mark_todo(self):
        """Handle marking a todo as complete or incomplete."""
        try:
            todo_id = int(input("Enter todo ID: "))
            choice = input("Mark as (1) Complete or (2) Incomplete: ")

            if choice == "1":
                success, message, todo = self.service.mark_complete(todo_id)
            elif choice == "2":
                success, message, todo = self.service.mark_incomplete(todo_id)
            else:
                print("✗ Error: Invalid choice. Please enter 1 or 2.")
                return

            if success:
                print(f"✓ {message}")
            else:
                print(f"✗ Error: {message}")

        except ValueError:
            print("✗ Error: Please enter a valid number.")

    def run(self):
        """
        Main menu loop.

        Displays menu, accepts user input, and dispatches to handlers.
        Continues until user chooses to exit.
        """
        while True:
            self.display_menu()

            try:
                choice = input("Enter your choice (1-6): ")

                if choice == "1":
                    self.handle_add_todo()
                elif choice == "2":
                    self.handle_view_todos()
                elif choice == "3":
                    self.handle_update_todo()
                elif choice == "4":
                    self.handle_delete_todo()
                elif choice == "5":
                    self.handle_mark_todo()
                elif choice == "6":
                    print("\nGoodbye! Your todos will be cleared on exit.")
                    break
                else:
                    print("✗ Invalid choice. Please enter a number between 1 and 6.")

            except KeyboardInterrupt:
                print("\n\nGoodbye! Your todos will be cleared on exit.")
                break
            except Exception as e:
                print(f"✗ An unexpected error occurred: {e}")
