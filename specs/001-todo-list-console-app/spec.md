# Feature Specification: In-Memory Todo List Console App

**Feature Branch**: `001-todo-list-console-app`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "# Project Specification - In-Memory Todo List Console App (Hackathon 2 - Phase 1)

## Application Domain
A feature-rich console-based Todo List manager that allows users to create, view, update, and delete todo items with advanced organization features. All data is stored in-memory only (lost on exit).

## Functional Requirements

### Core Features
1. **Add Todo**
   - User can add a new todo item with title, optional description, priority level, tags, and due date.
   - Each todo gets a unique auto-increment ID.
   - Default status: "Pending", default priority: "Medium".
   - Support for optional tags and due date.

2. **List Todos**
   - Display all todos in a numbered list.
   - Show ID, Title, Status, Priority, Tags, Due Date, and short description (if any).

3. **Update Todo**
   - User can update title, description, status (Pending ↔ Completed), priority, tags, or due date by ID.

4. **Delete Todo**
   - User can delete a todo by ID.

5. **Mark as Completed/Pending**
   - Dedicated option or part of update to toggle status.

### Advanced Features
6. **Priorities & Tags/Categories**
   - User can assign priority levels (Low, Medium, High) to todo items.
   - User can add multiple tags/categories to organize todo items (e.g., work, home).
   - Priority and tag information is displayed with each todo.

7. **Search & Filter**
   - User can search todos by keyword in title or description.
   - User can filter todos by status, priority, or specific tag.
   - Support for combining multiple filter criteria.

8. **Sort Tasks**
   - User can sort todos by various criteria: ID, title, status, priority, creation date, or due date.
   - Support for ascending and descending sort order.

### Menu Interface
- Main menu with numbered options:
  1. Add Todo
  2. View All Todos
  3. Update Todo
  4. Mark Todo as Completed/Pending
  5. Delete Todo
  6. Search Todos
  7. Filter Todos
  8. Sort Todos
  9. Exit

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Todo Items (Priority: P1)

A user wants to add new todo items to their list to keep track of tasks they need to complete. The user opens the console app, selects the "Add Todo" option, enters a title and optional description, priority, tags, and due date, and the system creates a new todo with a unique ID, "Pending" status, and specified attributes.

**Why this priority**: This is the foundational feature that enables users to actually create items to manage, without which the app has no value.

**Independent Test**: Can be fully tested by adding a new todo item and verifying it appears in the list with correct attributes and status.

**Acceptance Scenarios**:

1. **Given** user is at the main menu, **When** user selects "Add Todo" and enters valid title, **Then** a new todo item is created with auto-increment ID, pending status, and displayed in the list
2. **Given** user is adding a todo, **When** user enters title, description, priority, tags, and due date, **Then** all information is saved with the todo item

---

### User Story 2 - View All Todos (Priority: P1)

A user wants to see all their todo items in one place to review what tasks they have. The user selects the "View All Todos" option and sees a numbered list of all todos with their ID, title, status, priority, tags, due date, and description.

**Why this priority**: Essential for users to see what they've added and track their tasks effectively.

**Independent Test**: Can be fully tested by adding several todo items and then viewing the complete list to verify all items display correctly.

**Acceptance Scenarios**:

1. **Given** user has multiple todos in the system, **When** user selects "View All Todos", **Then** all todos are displayed in a numbered list with ID, title, status, priority, tags, due date, and description
2. **Given** user has no todos in the system, **When** user selects "View All Todos", **Then** a message indicates no todos exist

---

### User Story 3 - Update Todo Items (Priority: P2)

A user wants to modify the details of an existing todo item, such as changing the title, description, status, priority, tags, or due date. The user selects the "Update Todo" option, specifies the todo ID, and modifies the desired fields.

**Why this priority**: Allows users to refine and maintain their todo list as their tasks evolve.

**Independent Test**: Can be fully tested by updating an existing todo and verifying the changes persist when viewing the list.

**Acceptance Scenarios**:

1. **Given** user has existing todos, **When** user selects "Update Todo" and provides valid ID and new information, **Then** the specified todo is updated with the new information
2. **Given** user attempts to update a non-existent todo, **When** user provides invalid ID, **Then** an error message is displayed and no changes occur

---

### User Story 4 - Mark Todo as Completed/Pending (Priority: P2)

A user wants to mark tasks as completed when finished, or revert completed tasks back to pending if needed. The user selects the "Mark Todo as Completed/Pending" option, specifies the todo ID, and toggles the status.

**Why this priority**: Core functionality for task management - marking completion is essential for tracking progress.

**Independent Test**: Can be fully tested by marking a todo as completed and verifying the status change when viewing the list.

**Acceptance Scenarios**:

1. **Given** user has a pending todo, **When** user marks it as completed, **Then** the todo status changes to "Completed"
2. **Given** user has a completed todo, **When** user marks it as pending, **Then** the todo status changes to "Pending"

---

### User Story 5 - Delete Todo Items (Priority: P3)

A user wants to remove todo items that are no longer needed. The user selects the "Delete Todo" option, specifies the todo ID, and the system removes that item from the list.

**Why this priority**: Provides users with the ability to clean up their todo list by removing obsolete items.

**Independent Test**: Can be fully tested by deleting a todo and verifying it no longer appears in the list.

**Acceptance Scenarios**:

1. **Given** user has existing todos, **When** user selects "Delete Todo" and provides valid ID, **Then** the specified todo is removed from the system
2. **Given** user attempts to delete a non-existent todo, **When** user provides invalid ID, **Then** an error message is displayed and no changes occur

---

### User Story 6 - Search Todos (Priority: P2)

A user wants to find specific todo items by searching for keywords in titles or descriptions. The user selects the "Search Todos" option, enters a keyword, and sees all matching todos.

**Why this priority**: Helps users quickly locate specific tasks in a large list.

**Independent Test**: Can be fully tested by adding multiple todos and searching for specific keywords to verify correct matches are returned.

**Acceptance Scenarios**:

1. **Given** user has multiple todos in the system, **When** user searches for a keyword present in a title, **Then** all todos with that keyword in the title are displayed
2. **Given** user has multiple todos in the system, **When** user searches for a keyword present in a description, **Then** all todos with that keyword in the description are displayed

---

### User Story 7 - Filter Todos (Priority: P2)

A user wants to view only specific todos based on criteria like status, priority, or tags. The user selects the "Filter Todos" option, chooses filter criteria, and sees only matching todos.

**Why this priority**: Helps users focus on relevant tasks based on their current needs.

**Independent Test**: Can be fully tested by adding todos with different attributes and applying various filters to verify correct filtering.

**Acceptance Scenarios**:

1. **Given** user has todos with different priorities, **When** user filters by priority "High", **Then** only high-priority todos are displayed
2. **Given** user has todos with different statuses, **When** user filters by status "Completed", **Then** only completed todos are displayed
3. **Given** user has todos with different tags, **When** user filters by tag "work", **Then** only todos with the "work" tag are displayed

---

### User Story 8 - Sort Todos (Priority: P3)

A user wants to organize the todo list in a specific order for better visibility. The user selects the "Sort Todos" option, chooses sorting criteria, and sees todos arranged accordingly.

**Why this priority**: Provides users with flexible organization options for better task management.

**Independent Test**: Can be fully tested by adding todos and sorting by different criteria to verify correct ordering.

**Acceptance Scenarios**:

1. **Given** user has multiple todos, **When** user sorts by priority, **Then** todos are displayed in priority order (High → Medium → Low)
2. **Given** user has multiple todos, **When** user sorts by title alphabetically, **Then** todos are displayed in alphabetical order
3. **Given** user has multiple todos, **When** user sorts by due date, **Then** todos are displayed in chronological order

---

### Edge Cases

- What happens when the user enters invalid input (non-numeric ID when expecting a number)?
- How does the system handle empty or very long titles/descriptions?
- What occurs when trying to perform operations on an empty todo list?
- How does the system handle duplicate menu selections or rapid inputs?
- What happens if the user tries to access an ID that doesn't exist?
- How does the system handle invalid date formats for due dates?
- What happens when filtering with multiple criteria that have no matches?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add new todo items with a title, optional description, priority, tags, and due date
- **FR-002**: System MUST assign a unique auto-increment ID to each todo item upon creation
- **FR-003**: System MUST set the default status of new todo items to "Pending" and default priority to "Medium"
- **FR-004**: System MUST display all todo items in a numbered list format showing ID, title, status, priority, tags, due date, and description
- **FR-005**: System MUST allow users to update the title, description, status, priority, tags, or due date of existing todo items by ID
- **FR-006**: System MUST allow users to mark todo items as completed or pending by ID
- **FR-007**: System MUST allow users to delete todo items by ID
- **FR-008**: System MUST provide a main menu with numbered options for all core and advanced functions
- **FR-009**: System MUST handle invalid user inputs gracefully with appropriate error messages
- **FR-010**: System MUST maintain all data in-memory only with no persistence to files or databases
- **FR-011**: System MUST support priority levels (Low, Medium, High) for todo items
- **FR-012**: System MUST support multiple tags per todo item for categorization
- **FR-013**: System MUST allow users to search todos by keyword in title or description
- **FR-014**: System MUST allow users to filter todos by status, priority, or tag
- **FR-015**: System MUST allow users to sort todos by various criteria (ID, title, status, priority, creation date, due date)
- **FR-016**: System MUST support optional due dates for todo items

### Key Entities *(include if feature involves data)*

- **Todo Item**: Represents a single task with an auto-increment ID, title, optional description, status (Pending/Completed), priority (Low/Medium/High), tags (list of strings), due date (optional), and creation timestamp
- **Todo List**: Collection of Todo Items managed in-memory during the application session

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new todo item in under 30 seconds from the main menu
- **SC-002**: Users can view all todos in a clearly formatted list within 1 second of selecting the option
- **SC-003**: 95% of user operations (add, update, delete, mark, search, filter, sort) complete successfully without system errors
- **SC-004**: The application maintains responsive performance with up to 1000 todo items in memory
- **SC-005**: Users can successfully navigate the menu system and complete desired operations with minimal confusion
- **SC-006**: All data remains in-memory only with no files created on the user's system during operation
- **SC-007**: Search functionality returns results within 1 second for up to 1000 items
- **SC-008**: Filter and sort operations complete within 1 second for up to 1000 items