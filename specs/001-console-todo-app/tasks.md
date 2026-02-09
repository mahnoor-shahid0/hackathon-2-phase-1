---
description: "Task list for In-Memory Console Todo Application implementation"
---

# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-commands.md

**Tests**: No automated tests for Phase I - manual console testing only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, at repository root
- Paths: `src/models/`, `src/services/`, `src/cli/`, `src/main.py`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create src directory structure (src/models/, src/services/, src/cli/)
- [x] T002 [P] Create empty __init__.py files in src/models/, src/services/, src/cli/
- [x] T003 [P] Create .gitignore file with Python patterns (__pycache__, *.pyc, .venv/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Todo model class in src/models/todo.py with id, title, is_completed fields
- [x] T005 Create TodoService class in src/services/todo_service.py with empty dictionary storage and ID counter
- [x] T006 Implement input validation helper functions in src/services/todo_service.py (validate_title, validate_id)
- [x] T007 Create CLI menu framework in src/cli/menu.py with main menu display and input loop
- [x] T008 Create main entry point in src/main.py that initializes TodoService and starts menu loop

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view their complete list

**Independent Test**: Launch application, add 3 todos with different titles, view the list showing all 3 todos with IDs and status

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add_todo method in src/services/todo_service.py (validate title, assign ID, store in dict, return success)
- [x] T010 [P] [US1] Implement get_all_todos method in src/services/todo_service.py (return sorted list by ID)
- [x] T011 [US1] Implement handle_add_todo function in src/cli/menu.py (prompt for title, call service, display result)
- [x] T012 [US1] Implement handle_view_todos function in src/cli/menu.py (call service, format table output with ID/Status/Title)
- [x] T013 [US1] Wire add and view commands to menu options 1 and 2 in src/cli/menu.py
- [x] T014 [US1] Add error handling for empty titles and display formatting in src/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

**Manual Test Checklist for US1**:
- [ ] Add todo with valid title → shows success with ID
- [ ] Add todo with empty title → shows error message
- [ ] Add 3 todos → all appear in view with correct IDs
- [ ] View empty list → shows "No todos yet" message
- [ ] View list with todos → shows table format with status indicators

---

## Phase 4: User Story 2 - Mark Todos Complete/Incomplete (Priority: P2)

**Goal**: Enable users to toggle completion status of todos

**Independent Test**: Create 3 todos, mark todo ID 2 as complete, view list to verify status changed, mark it incomplete again

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement mark_complete method in src/services/todo_service.py (validate ID exists, set is_completed=True)
- [x] T016 [P] [US2] Implement mark_incomplete method in src/services/todo_service.py (validate ID exists, set is_completed=False)
- [x] T017 [US2] Implement handle_mark_todo function in src/cli/menu.py (prompt for ID and choice, call service, display result)
- [x] T018 [US2] Wire mark command to menu option 5 in src/cli/menu.py
- [x] T019 [US2] Add validation for status choice (1 or 2) and error handling in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

**Manual Test Checklist for US2**:
- [ ] Mark incomplete todo as complete → status changes to ✓
- [ ] Mark complete todo as incomplete → status changes to ○
- [ ] Try to mark non-existent ID → shows error message
- [ ] Enter invalid status choice → shows error message

---

## Phase 5: User Story 3 - Delete Todos (Priority: P3)

**Goal**: Enable users to remove todos from the list

**Independent Test**: Create 5 todos, delete todo ID 3, view list to verify it's gone and other todos remain

### Implementation for User Story 3

- [x] T020 [US3] Implement delete_todo method in src/services/todo_service.py (validate ID exists, remove from dict)
- [x] T021 [US3] Implement handle_delete_todo function in src/cli/menu.py (prompt for ID, call service, display result)
- [x] T022 [US3] Wire delete command to menu option 4 in src/cli/menu.py
- [x] T023 [US3] Add error handling for non-existent IDs in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

**Manual Test Checklist for US3**:
- [ ] Delete existing todo → removed from list
- [ ] Try to delete non-existent ID → shows error message
- [ ] Delete all todos → view shows empty list message
- [ ] Remaining todos keep their original IDs after deletion

---

## Phase 6: User Story 4 - Update Todo Details (Priority: P4)

**Goal**: Enable users to modify todo titles

**Independent Test**: Create todo with title "Buy milk", update it to "Buy milk and eggs", verify title changed while ID and status preserved

### Implementation for User Story 4

- [x] T024 [US4] Implement update_todo method in src/services/todo_service.py (validate ID exists, validate new title, update title field)
- [x] T025 [US4] Implement handle_update_todo function in src/cli/menu.py (prompt for ID and new title, call service, display result)
- [x] T026 [US4] Wire update command to menu option 3 in src/cli/menu.py
- [x] T027 [US4] Add validation for empty new titles and error handling in src/cli/menu.py

**Checkpoint**: All user stories should now be independently functional

**Manual Test Checklist for US4**:
- [ ] Update todo title → title changes, ID and status preserved
- [ ] Try to update non-existent ID → shows error message
- [ ] Try to update with empty title → shows error message
- [ ] Update completed todo → remains marked as complete

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T028 [P] Add comprehensive input validation for non-numeric inputs in src/cli/menu.py (try-except blocks)
- [x] T029 [P] Implement exit command (option 6) with goodbye message in src/cli/menu.py
- [x] T030 [P] Add visual separators and formatting improvements to menu display in src/cli/menu.py
- [x] T031 Validate all error messages match contracts/cli-commands.md specifications
- [x] T032 Test with 100+ todos to verify performance meets <100ms requirement
- [x] T033 Run complete manual test suite from specs/001-console-todo-app/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Requires US1 for viewing status changes
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Requires US1 for viewing deletions
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Requires US1 for viewing updates

### Within Each User Story

- Service methods before CLI handlers
- CLI handlers before menu wiring
- Core implementation before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Within User Story 1: T009 and T010 can run in parallel (different methods)
- Within User Story 2: T015 and T016 can run in parallel (different methods)
- Once Foundational phase completes, different user stories can be worked on in parallel by different team members
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch service methods together:
Task: "Implement add_todo method in src/services/todo_service.py"
Task: "Implement get_all_todos method in src/services/todo_service.py"

# Then CLI handlers sequentially (depend on service methods):
Task: "Implement handle_add_todo function in src/cli/menu.py"
Task: "Implement handle_view_todos function in src/cli/menu.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently using manual test checklist
5. Demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (P1 - highest priority)
   - Developer B: User Story 2 (P2)
   - Developer C: User Story 3 (P3)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests for Phase I - use manual test checklists
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 33
- Setup: 3 tasks
- Foundational: 5 tasks (BLOCKING)
- User Story 1 (P1): 6 tasks
- User Story 2 (P2): 5 tasks
- User Story 3 (P3): 4 tasks
- User Story 4 (P4): 4 tasks
- Polish: 6 tasks

**Parallel Opportunities**: 11 tasks marked [P]

**MVP Scope**: Phases 1-3 (14 tasks) delivers User Story 1 - Create and View Todos

**Independent Test Criteria**:
- US1: Add and view todos works standalone
- US2: Mark complete/incomplete works with US1
- US3: Delete works with US1
- US4: Update works with US1
