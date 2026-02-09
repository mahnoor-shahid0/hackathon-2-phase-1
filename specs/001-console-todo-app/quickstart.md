# Quickstart Guide: In-Memory Console Todo Application

**Feature**: 001-console-todo-app
**Created**: 2026-02-09
**Purpose**: Instructions for running and using the todo application

## Prerequisites

- Python 3.13 or higher installed
- Terminal/Command Prompt access
- No additional dependencies required (standard library only)

## Installation

**Option 1: Clone Repository**
```bash
git clone <repository-url>
cd hackathon_2_phase_!
git checkout 001-console-todo-app
```

**Option 2: Already in Repository**
```bash
git checkout 001-console-todo-app
```

## Running the Application

### Start the Application

```bash
python src/main.py
```

### Expected Output

```
=== Todo Application ===

1. Add Todo
2. View All Todos
3. Update Todo
4. Delete Todo
5. Mark Todo Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

## Usage Examples

### Example 1: Add Your First Todo

1. Start the application
2. Enter `1` to select "Add Todo"
3. When prompted "Enter todo title: ", type `Buy groceries`
4. Press Enter

**Expected Output**:
```
✓ Todo created successfully! (ID: 1)
```

### Example 2: View Your Todos

1. From the main menu, enter `2` to select "View All Todos"

**Expected Output**:
```
=== Your Todos ===

ID | Status | Title
---|--------|------------------
1  | ○      | Buy groceries

Total: 1 todos (0 completed, 1 incomplete)
```

### Example 3: Mark Todo as Complete

1. From the main menu, enter `5` to select "Mark Todo Complete/Incomplete"
2. When prompted "Enter todo ID: ", type `1`
3. When prompted "Mark as (1) Complete or (2) Incomplete: ", type `1`

**Expected Output**:
```
✓ Todo marked as complete!
```

### Example 4: Update a Todo

1. From the main menu, enter `3` to select "Update Todo"
2. When prompted "Enter todo ID: ", type `1`
3. When prompted "Enter new title: ", type `Buy groceries and milk`

**Expected Output**:
```
✓ Todo updated successfully!
```

### Example 5: Delete a Todo

1. From the main menu, enter `4` to select "Delete Todo"
2. When prompted "Enter todo ID to delete: ", type `1`

**Expected Output**:
```
✓ Todo deleted successfully!
```

### Example 6: Exit the Application

1. From the main menu, enter `6` to select "Exit"

**Expected Output**:
```
Goodbye! Your todos will be cleared on exit.
```

## Complete Workflow Example

```
$ python src/main.py

=== Todo Application ===

1. Add Todo
2. View All Todos
3. Update Todo
4. Delete Todo
5. Mark Todo Complete/Incomplete
6. Exit

Enter your choice (1-6): 1
Enter todo title: Buy groceries
✓ Todo created successfully! (ID: 1)

Enter your choice (1-6): 1
Enter todo title: Call dentist
✓ Todo created successfully! (ID: 2)

Enter your choice (1-6): 1
Enter todo title: Finish project report
✓ Todo created successfully! (ID: 3)

Enter your choice (1-6): 2

=== Your Todos ===

ID | Status | Title
---|--------|------------------
1  | ○      | Buy groceries
2  | ○      | Call dentist
3  | ○      | Finish project report

Total: 3 todos (0 completed, 3 incomplete)

Enter your choice (1-6): 5
Enter todo ID: 2
Mark as (1) Complete or (2) Incomplete: 1
✓ Todo marked as complete!

Enter your choice (1-6): 2

=== Your Todos ===

ID | Status | Title
---|--------|------------------
1  | ○      | Buy groceries
2  | ✓      | Call dentist
3  | ○      | Finish project report

Total: 3 todos (1 completed, 2 incomplete)

Enter your choice (1-6): 6
Goodbye! Your todos will be cleared on exit.
```

## Common Issues & Solutions

### Issue: "python: command not found"

**Solution**: Try `python3` instead:
```bash
python3 src/main.py
```

### Issue: "No module named 'src'"

**Solution**: Make sure you're in the repository root directory:
```bash
pwd  # Should show: .../hackathon_2_phase_!
ls   # Should show: src/ directory
```

### Issue: Application crashes on invalid input

**Solution**: This should not happen. If it does, please report as a bug. The application is designed to handle all invalid inputs gracefully.

### Issue: Todos disappear after closing

**Solution**: This is expected behavior. The application stores todos in memory only. All data is lost when you exit or restart the application.

## Testing the Application

### Manual Test Checklist

**Basic Operations**:
- [ ] Add a todo with valid title
- [ ] View empty list (shows "No todos yet")
- [ ] View list with todos (shows table format)
- [ ] Update a todo's title
- [ ] Mark todo as complete
- [ ] Mark todo as incomplete
- [ ] Delete a todo
- [ ] Exit application

**Error Handling**:
- [ ] Try to add todo with empty title (should show error)
- [ ] Try to update non-existent ID (should show error)
- [ ] Try to delete non-existent ID (should show error)
- [ ] Enter invalid menu choice (should show error)
- [ ] Enter non-numeric input when number expected (should show error)

**Edge Cases**:
- [ ] Add todo with very long title (200 characters)
- [ ] Add todo with only spaces (should show error)
- [ ] Add 100+ todos (should work without slowdown)
- [ ] Delete all todos and view list (should show empty message)

## Performance Expectations

- **Startup Time**: < 1 second
- **Operation Response**: < 100ms for all operations
- **Large Lists**: Supports 100+ todos without noticeable delay
- **Memory Usage**: < 1 MB for typical usage (< 100 todos)

## Data Persistence

**Important**: This is an in-memory application. All todos are stored in RAM and will be lost when:
- You exit the application (option 6)
- You close the terminal window
- You restart your computer
- The application crashes

This is intentional for Phase I. Future phases will add database persistence.

## Next Steps

After successfully running the application:

1. **Validate Success Criteria**: Check that all requirements from spec.md are met
2. **Report Issues**: Document any bugs or unexpected behavior
3. **Prepare for Phase II**: Consider how to add database persistence
4. **Prepare for Phase III**: Consider how to add web API and chatbot interfaces

## Support

For issues or questions:
- Check the specification: `specs/001-console-todo-app/spec.md`
- Review the implementation plan: `specs/001-console-todo-app/plan.md`
- Check the data model: `specs/001-console-todo-app/data-model.md`
- Review CLI contracts: `specs/001-console-todo-app/contracts/cli-commands.md`

## Development Environment

**Recommended Setup**:
- Python 3.13+ (required)
- UV environment manager (optional, for Phase I)
- Code editor with Python support (VS Code, PyCharm, etc.)
- Git for version control

**No Additional Dependencies**: This application uses only Python's standard library. No `pip install` or `requirements.txt` needed for Phase I.
