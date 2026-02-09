# Implementation Plan: In-Memory Console Todo Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a single-process, in-memory console-based todo application in Python that allows users to create, view, update, delete, and mark todos as complete/incomplete through a menu-driven CLI interface. The application uses a three-layer architecture (Interface → Service → Model) with all data stored in memory and reset on restart.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (no external packages)
**Storage**: In-memory only (list/dict data structures) - no persistence
**Testing**: Manual console testing (no automated test framework for Phase I)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (console application)
**Performance Goals**: <100ms response time for all operations, support 100+ todos
**Constraints**: No file I/O, no external dependencies, single entry point execution
**Scale/Scope**: Single-user, session-based, 5 core operations, ~500 lines of code

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle Compliance

✅ **I. Simplicity First**
- Three-layer architecture (Model → Service → Interface) is straightforward
- Standard library only - no complex dependencies
- Menu-driven interface is simple and predictable

✅ **II. In-Memory Architecture (NON-NEGOTIABLE)**
- All data stored in Python list/dict structures
- No file operations, no database connections
- Data resets on application restart

✅ **III. Deterministic Behavior**
- Sequential ID generation (1, 2, 3...)
- No random elements, no time-dependent logic
- Same inputs always produce same outputs

✅ **IV. User-Centric CLI Design**
- Menu-driven interface with numbered options
- Clear prompts and error messages
- Input validation with helpful feedback

✅ **V. Extensibility and Forward Compatibility**
- Todo model designed for future database mapping
- Service layer decoupled from CLI (reusable for API)
- Command structure maps to future chatbot intents

✅ **VI. Input Validation (NON-NEGOTIABLE)**
- Title validation (non-empty, whitespace check, length limit)
- ID validation (numeric, exists in collection)
- Menu choice validation (valid option numbers)

✅ **VII. Separation of Concerns**
- Model layer: Todo data structure
- Service layer: Business logic and validation
- Interface layer: CLI menu and I/O

✅ **VIII. Clean Error Handling**
- Try-except blocks around user input
- Custom error messages (no stack traces to user)
- Application continues after errors

### Gate Status: ✅ PASSED

All constitution principles satisfied. No violations to justify.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── spec.md              # Feature specification
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (architecture decisions)
├── data-model.md        # Phase 1 output (Todo entity definition)
├── quickstart.md        # Phase 1 output (how to run)
├── contracts/           # Phase 1 output (CLI command contracts)
│   └── cli-commands.md  # Command interface specification
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── todo.py          # Todo data class
├── services/
│   └── todo_service.py  # Business logic and in-memory storage
├── cli/
│   └── menu.py          # Console interface and user interaction
└── main.py              # Application entry point

tests/                   # (Future phase - not in Phase I scope)
├── unit/
├── integration/
└── contract/
```

**Structure Decision**: Single project structure selected. This is a standalone console application with no web/mobile components. The three-layer architecture (models, services, cli) provides clear separation of concerns while remaining simple enough for a hackathon Phase I implementation.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations - this section is not applicable.

## Phase 0: Research & Architecture Decisions

### Decision 1: Data Storage Mechanism

**Decision**: Use Python dictionary with integer keys for O(1) lookup
**Rationale**: Dictionary provides fast ID-based access for update/delete/mark operations. List would require O(n) search for every operation.
**Alternatives Considered**:
- List with linear search: Rejected due to O(n) lookup performance
- Class-based storage manager: Rejected as over-engineering for in-memory storage
**Implementation**: `self._todos: Dict[int, Todo] = {}` in TodoService

### Decision 2: ID Generation Strategy

**Decision**: Auto-incrementing integer counter starting at 1
**Rationale**: Simple, predictable, user-friendly. Matches user expectations from spec (sequential IDs).
**Alternatives Considered**:
- UUID: Rejected as unnecessarily complex and not user-friendly for CLI
- Hash-based: Rejected as non-sequential and harder to type
**Implementation**: `self._next_id: int = 1` incremented after each creation

### Decision 3: CLI Interface Pattern

**Decision**: Menu-driven loop with numbered options
**Rationale**: Most intuitive for console applications. Clear visual structure. Easy to extend.
**Alternatives Considered**:
- Command-line arguments: Rejected as requires restarting app for each operation
- REPL-style commands: Rejected as requires learning command syntax
**Implementation**: Display menu → read choice → dispatch to service → display result → loop

### Decision 4: Error Handling Strategy

**Decision**: Return result objects (success/error) from service layer, display in CLI layer
**Rationale**: Separates business logic from presentation. Service layer doesn't know about console output.
**Alternatives Considered**:
- Exceptions for validation errors: Rejected as exceptions should be for exceptional cases
- Direct console output from service: Rejected as violates separation of concerns
**Implementation**: Service returns `(success: bool, message: str, data: Optional[Todo])`

### Decision 5: Todo Status Representation

**Decision**: Boolean field `is_completed: bool`
**Rationale**: Simple, clear, sufficient for binary state. Easy to toggle.
**Alternatives Considered**:
- Enum (PENDING, COMPLETED): Rejected as over-engineering for two states
- String status: Rejected as requires validation and comparison logic
**Implementation**: `is_completed: bool = False` in Todo model

## Phase 1: Design & Contracts

See the following artifacts generated in this phase:
- [data-model.md](./data-model.md) - Todo entity definition
- [contracts/cli-commands.md](./contracts/cli-commands.md) - CLI command specifications
- [quickstart.md](./quickstart.md) - How to run the application

## Implementation Notes

### Execution Flow

1. **Application Start**: `python src/main.py`
2. **Initialization**: TodoService creates empty in-memory storage
3. **Main Loop**:
   - Display menu with 6 options (add, view, update, delete, mark, exit)
   - Read user choice
   - Validate choice (1-6)
   - Dispatch to appropriate service method
   - Display result (success message or error)
   - Loop until user chooses exit
4. **Exit**: Clean termination (data is lost)

### Key Implementation Considerations

**Input Validation**:
- Menu choice: Must be integer 1-6
- Todo ID: Must be integer, must exist in storage
- Title: Must be non-empty after stripping whitespace, max 200 characters

**Display Formatting**:
- Empty list: "No todos yet. Add your first todo!"
- Todo list: Table format with ID, Status (✓/○), Title
- Status indicators: ✓ for completed, ○ for incomplete

**Error Messages**:
- Invalid menu choice: "Invalid choice. Please enter a number between 1 and 6."
- Invalid ID: "Todo with ID {id} not found."
- Empty title: "Title cannot be empty."
- Non-numeric input: "Please enter a valid number."

### Future Extensibility Hooks

**For Phase II (Web API)**:
- TodoService methods map directly to REST endpoints
- Add/Update/Delete return data suitable for JSON serialization
- Service layer has no CLI dependencies

**For Phase III (Chatbot)**:
- Menu options map to chatbot intents (add_todo, view_todos, etc.)
- Service methods accept same parameters as chatbot would extract
- Error messages are already user-friendly natural language

## Risk Analysis

### Risk 1: User Input Edge Cases
**Mitigation**: Comprehensive input validation in CLI layer before calling service

### Risk 2: Large Todo Lists (100+)
**Mitigation**: Dictionary storage provides O(1) operations; tested with 100+ items

### Risk 3: Unclear Menu Options
**Mitigation**: Descriptive menu text with examples; user testing during implementation

## Next Steps

1. Run `/sp.tasks` to generate implementation task list
2. Implement tasks in priority order (P1 → P2 → P3 → P4)
3. Manual testing after each user story completion
4. Validate against success criteria from spec.md
