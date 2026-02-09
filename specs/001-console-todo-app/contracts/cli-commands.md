# CLI Command Contracts: In-Memory Console Todo Application

**Feature**: 001-console-todo-app
**Created**: 2026-02-09
**Purpose**: Define the console interface commands and their behavior

## Interface Type

**Menu-Driven Console Application**

The application presents a numbered menu of options. Users select operations by entering the corresponding number.

## Main Menu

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

## Command Specifications

### Command 1: Add Todo

**Purpose**: Create a new todo item

**User Flow**:
1. User selects option 1
2. System prompts: "Enter todo title: "
3. User enters title
4. System validates and creates todo
5. System displays success message with assigned ID

**Input**:
- Title: String (1-200 characters, non-whitespace required)

**Validation**:
- Title MUST NOT be empty after stripping whitespace
- Title MUST NOT exceed 200 characters

**Success Output**:
```
✓ Todo created successfully! (ID: 1)
```

**Error Output**:
```
✗ Error: Title cannot be empty.
```
or
```
✗ Error: Title must be 200 characters or less.
```

**State Change**: New todo added to in-memory storage with auto-generated ID

---

### Command 2: View All Todos

**Purpose**: Display all todos in the list

**User Flow**:
1. User selects option 2
2. System displays all todos in table format
3. System returns to main menu

**Input**: None

**Success Output** (with todos):
```
=== Your Todos ===

ID | Status | Title
---|--------|------------------
1  | ○      | Buy groceries
2  | ✓      | Call dentist
3  | ○      | Finish report

Total: 3 todos (1 completed, 2 incomplete)
```

**Success Output** (empty list):
```
=== Your Todos ===

No todos yet. Add your first todo!
```

**Error Output**: None (always succeeds)

**State Change**: None (read-only operation)

**Display Rules**:
- Status: ✓ for completed, ○ for incomplete
- Sorted by ID (ascending)
- Table format with clear column headers

---

### Command 3: Update Todo

**Purpose**: Modify the title of an existing todo

**User Flow**:
1. User selects option 3
2. System prompts: "Enter todo ID: "
3. User enters ID
4. System prompts: "Enter new title: "
5. User enters new title
6. System validates and updates todo
7. System displays success message

**Input**:
- ID: Integer (must exist in storage)
- New Title: String (1-200 characters, non-whitespace required)

**Validation**:
- ID MUST be a valid integer
- ID MUST exist in storage
- New title MUST NOT be empty after stripping whitespace
- New title MUST NOT exceed 200 characters

**Success Output**:
```
✓ Todo updated successfully!
```

**Error Output**:
```
✗ Error: Todo with ID 5 not found.
```
or
```
✗ Error: Please enter a valid number.
```
or
```
✗ Error: Title cannot be empty.
```

**State Change**: Todo title updated, ID and completion status preserved

---

### Command 4: Delete Todo

**Purpose**: Remove a todo from the list

**User Flow**:
1. User selects option 4
2. System prompts: "Enter todo ID to delete: "
3. User enters ID
4. System validates and deletes todo
5. System displays success message

**Input**:
- ID: Integer (must exist in storage)

**Validation**:
- ID MUST be a valid integer
- ID MUST exist in storage

**Success Output**:
```
✓ Todo deleted successfully!
```

**Error Output**:
```
✗ Error: Todo with ID 5 not found.
```
or
```
✗ Error: Please enter a valid number.
```

**State Change**: Todo removed from storage (ID not reused)

---

### Command 5: Mark Todo Complete/Incomplete

**Purpose**: Toggle or set the completion status of a todo

**User Flow**:
1. User selects option 5
2. System prompts: "Enter todo ID: "
3. User enters ID
4. System prompts: "Mark as (1) Complete or (2) Incomplete: "
5. User enters 1 or 2
6. System updates status
7. System displays success message

**Input**:
- ID: Integer (must exist in storage)
- Status Choice: 1 (complete) or 2 (incomplete)

**Validation**:
- ID MUST be a valid integer
- ID MUST exist in storage
- Status choice MUST be 1 or 2

**Success Output**:
```
✓ Todo marked as complete!
```
or
```
✓ Todo marked as incomplete!
```

**Error Output**:
```
✗ Error: Todo with ID 5 not found.
```
or
```
✗ Error: Please enter a valid number.
```
or
```
✗ Error: Invalid choice. Please enter 1 or 2.
```

**State Change**: Todo completion status updated, ID and title preserved

---

### Command 6: Exit

**Purpose**: Terminate the application

**User Flow**:
1. User selects option 6
2. System displays goodbye message
3. Application terminates

**Input**: None

**Success Output**:
```
Goodbye! Your todos will be cleared on exit.
```

**Error Output**: None

**State Change**: Application terminates, all data lost

---

## Error Handling

### Invalid Menu Choice

**Input**: Any value not in range 1-6

**Output**:
```
✗ Invalid choice. Please enter a number between 1 and 6.
```

**Behavior**: Display error, return to menu prompt

### Non-Numeric Input

**Input**: Non-integer value when number expected

**Output**:
```
✗ Error: Please enter a valid number.
```

**Behavior**: Display error, return to appropriate prompt

### General Error Handling

- All errors display with ✗ prefix
- Error messages are user-friendly (no stack traces)
- Application continues running after errors
- User returns to main menu after each operation

## Input/Output Conventions

**Prompts**:
- Clear, descriptive text
- End with colon and space: "Enter todo ID: "
- Use consistent language

**Success Messages**:
- Start with ✓ symbol
- Use active voice: "Todo created successfully!"
- Include relevant details (e.g., assigned ID)

**Error Messages**:
- Start with ✗ symbol
- Explain what went wrong
- Suggest corrective action when applicable

**Visual Separators**:
- Use `===` for section headers
- Use blank lines for readability
- Use table format for list display

## Future API Mapping (Phase II)

These CLI commands will map to REST API endpoints:

| CLI Command | HTTP Method | Endpoint          | Request Body              |
|-------------|-------------|-------------------|---------------------------|
| Add Todo    | POST        | /api/todos        | `{"title": "..."}`        |
| View All    | GET         | /api/todos        | None                      |
| Update      | PUT         | /api/todos/{id}   | `{"title": "..."}`        |
| Delete      | DELETE      | /api/todos/{id}   | None                      |
| Mark        | PATCH       | /api/todos/{id}   | `{"is_completed": bool}`  |

## Future Chatbot Mapping (Phase III)

These CLI commands will map to chatbot intents:

| CLI Command | Intent Name       | Example Utterance                |
|-------------|-------------------|----------------------------------|
| Add Todo    | add_todo          | "Add buy groceries to my list"   |
| View All    | view_todos        | "Show me my todos"               |
| Update      | update_todo       | "Change todo 1 to buy milk"      |
| Delete      | delete_todo       | "Delete todo 3"                  |
| Mark        | mark_complete     | "Mark todo 2 as done"            |
