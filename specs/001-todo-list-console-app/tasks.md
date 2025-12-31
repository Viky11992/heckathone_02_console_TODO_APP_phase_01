# Tasks: In-Memory Todo List Console App

**Feature**: 001-todo-list-console-app
**Created**: 2025-12-31
**Status**: Complete

## Implementation Strategy

MVP approach: Implement User Story 1 (Add Todo) first to create a minimal working application, then incrementally add other features. Each user story builds on the previous ones while remaining independently testable. Later expanded to include advanced features: priorities, tags, search, filter, and sort capabilities.

## Dependencies

- User Story 2 (View Todos) depends on User Story 1 (Add Todo) for data
- User Stories 3, 4, 5 depend on User Story 1 for data creation
- User Stories 3, 4, 5 depend on User Story 2 for verification
- User Stories 6, 7, 8 (Search, Filter, Sort) depend on core functionality

## Parallel Execution Examples

- T005 [P] [US2] and T008 [P] [US3] can run in parallel (different UI functions)
- T010 [P] [US4] and T012 [P] [US5] can run in parallel (similar complexity)
- Unit tests can be written in parallel with implementation

## Phase 1: Setup

### Goal
Initialize project structure and foundational components

### Independent Test Criteria
Project structure matches plan, all files exist with basic content

### Tasks

- [X] T001 Create project directory structure in D:/heckathone_02/phase_01/
- [X] T002 Create main.py with basic application entry point
- [X] T003 Create todo.py with empty file for model implementation
- [X] T004 Create ui.py with empty file for UI functions
- [X] T005 Create tests/ directory with __init__.py
- [X] T006 Create tests/test_todo.py with empty file for Todo tests
- [X] T007 Create tests/test_ui.py with empty file for UI tests
- [X] T008 Create README.md with project description
- [X] T009 Create requirements.txt (empty for compatibility)

## Phase 2: Foundational Components

### Goal
Implement core data models and validation logic

### Independent Test Criteria
Todo class can be instantiated with proper validation, TodoManager can store and retrieve todos

### Tasks

- [X] T010 [P] Create Todo class in todo.py with id, title, description, status, created_at fields
- [X] T011 [P] Implement Todo class validation methods (title length, description length, status enum)
- [X] T012 [P] Create TodoManager class in todo.py with todos list and next_id counter
- [X] T013 [P] Implement TodoManager.add_todo method with auto-increment ID and default status
- [X] T014 [P] Implement TodoManager.get_all_todos method
- [X] T015 [P] Implement TodoManager.get_todo_by_id method
- [X] T016 [P] Implement TodoManager.update_todo method with field validation
- [X] T017 [P] Implement TodoManager.delete_todo method
- [X] T018 [P] Implement TodoManager.mark_todo_status method
- [X] T019 [P] Add proper docstrings to all classes and methods in todo.py

## Phase 3: User Story 1 - Add Todo Items (Priority: P1)

### Goal
Enable users to add new todo items with title and optional description, creating a new todo with auto-increment ID and "Pending" status

### Independent Test Criteria
Can add a new todo item and verify it appears in the list with correct attributes and status

### Acceptance Scenarios
1. Given user is at the main menu, When user selects "Add Todo" and enters valid title, Then a new todo item is created with auto-increment ID, pending status, and displayed in the list
2. Given user is adding a todo, When user enters title and optional description, Then both title and description are saved with the todo item

### Tasks

- [X] T020 [P] [US1] Create display_menu function in ui.py to show main menu options
- [X] T021 [P] [US1] Create get_user_input function in ui.py for general input handling
- [X] T022 [P] [US1] Create get_todo_input function in ui.py to get title and description from user
- [X] T023 [P] [US1] Create display_add_todo_prompt function in ui.py to prompt for todo details
- [X] T024 [P] [US1] Create display_success_message function in ui.py to show success feedback
- [X] T025 [US1] Integrate add todo functionality in main.py using TodoManager and UI functions
- [X] T026 [US1] Add error handling for invalid input in add todo flow
- [X] T027 [US1] Test adding todo with title only (no description)
- [X] T028 [US1] Test adding todo with both title and description
- [X] T029 [US1] Test validation for title length (max 200 chars)
- [X] T030 [US1] Test validation for description length (max 1000 chars)

## Phase 4: User Story 2 - View All Todos (Priority: P1)

### Goal
Enable users to see all their todo items in one place with ID, title, status, and description

### Independent Test Criteria
Can add several todo items and then view the complete list to verify all items display correctly

### Acceptance Scenarios
1. Given user has multiple todos in the system, When user selects "View All Todos", Then all todos are displayed in a numbered list with ID, title, status, and description
2. Given user has no todos in the system, When user selects "View All Todos", Then a message indicates no todos exist

### Tasks

- [X] T031 [P] [US2] Create display_todos function in ui.py to show all todos in numbered list
- [X] T032 [P] [US2] Create format_todo_display function in ui.py to format individual todo for display
- [X] T033 [P] [US2] Create display_empty_list_message function in ui.py to handle empty todo list
- [X] T034 [US2] Integrate view todos functionality in main.py using TodoManager and UI functions
- [X] T035 [US2] Test viewing todos when list is empty
- [X] T036 [US2] Test viewing todos when list has multiple items
- [X] T037 [US2] Test display format for todos with all fields populated
- [X] T038 [US2] Test display format for todos with optional description missing

## Phase 5: User Story 3 - Update Todo Items (Priority: P2)

### Goal
Enable users to modify the details of an existing todo item by ID

### Independent Test Criteria
Can update an existing todo and verify the changes persist when viewing the list

### Acceptance Scenarios
1. Given user has existing todos, When user selects "Update Todo" and provides valid ID and new information, Then the specified todo is updated with the new information
2. Given user attempts to update a non-existent todo, When user provides invalid ID, Then an error message is displayed and no changes occur

### Tasks

- [X] T039 [P] [US3] Create get_update_input function in ui.py to get todo ID and update fields
- [X] T040 [P] [US3] Create display_update_prompt function in ui.py to prompt for update details
- [X] T041 [P] [US3] Create display_update_success function in ui.py to show update confirmation
- [X] T042 [US3] Integrate update todo functionality in main.py using TodoManager and UI functions
- [X] T043 [US3] Add validation for update input fields
- [X] T044 [US3] Test updating existing todo with new title
- [X] T045 [US3] Test updating existing todo with new description
- [X] T046 [US3] Test updating existing todo with new status
- [X] T047 [US3] Test error handling when updating non-existent todo
- [X] T048 [US3] Test updating only specific fields (partial updates)

## Phase 6: User Story 4 - Mark Todo as Completed/Pending (Priority: P2)

### Goal
Enable users to mark tasks as completed when finished or revert completed tasks back to pending

### Independent Test Criteria
Can mark a todo as completed and verify the status change when viewing the list

### Acceptance Scenarios
1. Given user has a pending todo, When user marks it as completed, Then the todo status changes to "Completed"
2. Given user has a completed todo, When user marks it as pending, Then the todo status changes to "Pending"

### Tasks

- [X] T049 [P] [US4] Create get_todo_id_input function in ui.py to get todo ID for status change
- [X] T050 [P] [US4] Create get_status_choice_input function in ui.py to get desired status from user
- [X] T051 [P] [US4] Create display_status_change_prompt function in ui.py to prompt for status change
- [X] T052 [P] [US4] Create display_status_change_success function in ui.py to show status change confirmation
- [X] T053 [US4] Integrate mark todo status functionality in main.py using TodoManager and UI functions
- [X] T054 [US4] Add validation for status values ("Pending", "Completed")
- [X] T055 [US4] Test marking pending todo as completed
- [X] T056 [US4] Test marking completed todo as pending
- [X] T057 [US4] Test error handling when marking non-existent todo
- [X] T058 [US4] Test status validation with invalid status values

## Phase 7: User Story 5 - Delete Todo Items (Priority: P3)

### Goal
Enable users to remove todo items that are no longer needed by ID

### Independent Test Criteria
Can delete a todo and verify it no longer appears in the list

### Acceptance Scenarios
1. Given user has existing todos, When user selects "Delete Todo" and provides valid ID, Then the specified todo is removed from the system
2. Given user attempts to delete a non-existent todo, When user provides invalid ID, Then an error message is displayed and no changes occur

### Tasks

- [X] T059 [P] [US5] Create get_delete_todo_input function in ui.py to get todo ID for deletion
- [X] T060 [P] [US5] Create display_delete_confirmation function in ui.py to confirm deletion
- [X] T061 [P] [US5] Create display_delete_success function in ui.py to show deletion confirmation
- [X] T062 [US5] Integrate delete todo functionality in main.py using TodoManager and UI functions
- [X] T063 [US5] Test deleting existing todo
- [X] T064 [US5] Test error handling when deleting non-existent todo
- [X] T065 [US5] Test that deleted todo no longer appears in list

## Phase 8: User Story 6 - Search Todos (Priority: P2)

### Goal
Enable users to find specific todo items by searching for keywords in titles or descriptions

### Independent Test Criteria
Can search for todos by keyword and verify correct matches are returned

### Acceptance Scenarios
1. Given user has multiple todos in the system, When user searches for a keyword present in a title, Then all todos with that keyword in the title are displayed
2. Given user has multiple todos in the system, When user searches for a keyword present in a description, Then all todos with that keyword in the description are displayed

### Tasks

- [X] T066 [P] [US6] Implement search_todos method in TodoManager class
- [X] T067 [P] [US6] Create get_search_input function in ui.py to get search keyword from user
- [X] T068 [P] [US6] Create display_search_prompt function in ui.py to prompt for search keyword
- [X] T069 [US6] Integrate search functionality in main.py using TodoManager and UI functions
- [X] T070 [US6] Test searching for keyword in title
- [X] T071 [US6] Test searching for keyword in description
- [X] T072 [US6] Test searching with no matches
- [X] T073 [US6] Test searching with case-insensitive matching

## Phase 9: User Story 7 - Filter Todos (Priority: P2)

### Goal
Enable users to view only specific todos based on criteria like status, priority, or tags

### Independent Test Criteria
Can filter todos by various criteria and verify correct filtering

### Acceptance Scenarios
1. Given user has todos with different priorities, When user filters by priority "High", Then only high-priority todos are displayed
2. Given user has todos with different statuses, When user filters by status "Completed", Then only completed todos are displayed
3. Given user has todos with different tags, When user filters by tag "work", Then only todos with the "work" tag are displayed

### Tasks

- [X] T074 [P] [US7] Implement filter_todos method in TodoManager class
- [X] T075 [P] [US7] Create get_filter_input function in ui.py to get filter criteria from user
- [X] T076 [P] [US7] Create display_filter_prompt function in ui.py to prompt for filter criteria
- [X] T077 [US7] Integrate filter functionality in main.py using TodoManager and UI functions
- [X] T078 [US7] Test filtering by status
- [X] T079 [US7] Test filtering by priority
- [X] T080 [US7] Test filtering by tag
- [X] T081 [US7] Test combining multiple filter criteria

## Phase 10: User Story 8 - Sort Todos (Priority: P3)

### Goal
Enable users to organize the todo list in a specific order for better visibility

### Independent Test Criteria
Can sort todos by various criteria and verify correct ordering

### Acceptance Scenarios
1. Given user has multiple todos, When user sorts by priority, Then todos are displayed in priority order (High → Medium → Low)
2. Given user has multiple todos, When user sorts by title alphabetically, Then todos are displayed in alphabetical order
3. Given user has multiple todos, When user sorts by due date, Then todos are displayed in chronological order

### Tasks

- [X] T082 [P] [US8] Implement sort_todos method in TodoManager class
- [X] T083 [P] [US8] Create get_sort_input function in ui.py to get sort criteria from user
- [X] T084 [P] [US8] Create display_sort_prompt function in ui.py to prompt for sort criteria
- [X] T085 [US8] Integrate sort functionality in main.py using TodoManager and UI functions
- [X] T086 [US8] Test sorting by priority
- [X] T087 [US8] Test sorting by title
- [X] T088 [US8] Test sorting by status
- [X] T089 [US8] Test sorting by due date
- [X] T090 [US8] Test ascending/descending order options

## Phase 11: Enhanced Todo Model Features

### Goal
Add priority, tags, and due date functionality to the Todo model

### Independent Test Criteria
Todo class can handle priority, tags, and due date fields with proper validation

### Tasks

- [X] T091 [P] Add priority field to Todo class with validation
- [X] T092 [P] Add tags field to Todo class with validation
- [X] T093 [P] Add due_date field to Todo class with validation
- [X] T094 [P] Update Todo constructor to accept priority, tags, and due_date
- [X] T095 [P] Update Todo update method to handle new fields
- [X] T096 [P] Update TodoManager add_todo method to accept new fields
- [X] T097 [P] Update TodoManager update_todo method to handle new fields
- [X] T098 [P] Test Todo creation with all new fields
- [X] T099 [P] Test Todo validation for new fields
- [X] T100 [P] Test Todo update with all new fields

## Phase 12: Main Application Flow Enhancement

### Goal
Integrate all components into a cohesive application with expanded menu navigation

### Independent Test Criteria
Application runs continuously, responds to all menu selections (1-9), and handles graceful exit

### Tasks

- [X] T101 [P] Update main application loop in main.py to handle 9 menu options
- [X] T102 [P] Map new menu options (6-8) to corresponding functions in main.py
- [X] T103 [P] Update menu display function to show all 9 options
- [X] T104 [P] Add error handling for invalid menu selections (1-9)
- [X] T105 [P] Test complete application flow with all new features
- [X] T106 [P] Update README.md to document new features
- [X] T107 [P] Add input validation for all new user inputs in main.py
- [X] T108 [P] Add error message formatting for new features

## Phase 13: Testing & Validation

### Goal
Ensure all functionality (including new features) works correctly with proper test coverage

### Independent Test Criteria
All unit tests pass, integration tests validate complete workflows, code coverage meets requirements

### Tasks

- [X] T109 [P] Write unit tests for Todo class validation of new fields in tests/test_todo.py
- [X] T110 [P] Write unit tests for TodoManager search functionality in tests/test_todo.py
- [X] T111 [P] Write unit tests for TodoManager filter functionality in tests/test_todo.py
- [X] T112 [P] Write unit tests for TodoManager sort functionality in tests/test_todo.py
- [X] T113 [P] Write integration tests for search todo workflow in tests/test_todo.py
- [X] T114 [P] Write integration tests for filter todo workflow in tests/test_todo.py
- [X] T115 [P] Write integration tests for sort todo workflow in tests/test_todo.py
- [X] T116 [P] Update UI function tests for new input functions in tests/test_ui.py
- [X] T117 [P] Run all unit tests and ensure they pass
- [X] T118 [P] Measure code coverage and ensure >90% coverage
- [X] T119 [P] Test edge cases for new features: invalid dates, long tags, etc.

## Phase 14: Polish & Cross-Cutting Concerns

### Goal
Finalize the application with proper documentation, error handling, and performance validation

### Independent Test Criteria
Application meets all success criteria, follows constitution principles, and is ready for deployment

### Tasks

- [X] T120 [P] Add comprehensive docstrings to all new functions and methods
- [X] T121 [P] Add inline comments for complex logic in new features
- [X] T122 [P] Format code according to PEP 8 standards
- [X] T123 [P] Update README.md with setup and usage instructions for new features
- [X] T124 [P] Add error handling for all edge cases identified in spec for new features
- [X] T125 [P] Test application performance with 1000+ todos for new features
- [X] T126 [P] Validate all functional requirements from spec are met including new ones
- [X] T127 [P] Verify constitution compliance for all principles with new features
- [X] T128 [P] Test success criteria: search/filter/sort operations complete in under 1 second
- [X] T129 [P] Test success criteria: 95% operation success rate with all features
- [X] T130 [P] Verify no files are created on user system (in-memory only) with new features
- [X] T131 [P] Perform final integration test of complete application with all features
- [X] T132 [P] Clean up any temporary or debug code
- [X] T133 [P] Final review and validation against updated specification
- [X] T134 [P] Prepare final application for delivery with all new features