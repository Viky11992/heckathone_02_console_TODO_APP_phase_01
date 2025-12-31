# Data Model: In-Memory Todo List Console App

## Entity: Todo

**Description**: Represents a single todo item in the system

**Fields**:
- `id`: int (required, auto-increment, unique)
  - Generated automatically by TodoManager
  - Positive integer starting from 1
- `title`: str (required, max 200 characters)
  - Cannot be empty or whitespace only
  - Trimmed of leading/trailing whitespace
- `description`: str (optional, max 1000 characters)
  - Can be None or empty string
  - Trimmed of leading/trailing whitespace
- `status`: str (required, enum)
  - Valid values: "Pending", "Completed"
  - Default value: "Pending"
- `priority`: str (required, enum)
  - Valid values: "Low", "Medium", "High"
  - Default value: "Medium"
- `tags`: list[str] (optional)
  - List of tags for categorization
  - Max 50 characters per tag
  - Default value: empty list
- `due_date`: datetime (optional)
  - Optional due date for the task
  - Can be None if no due date set
- `created_at`: datetime (required, auto-generated)
  - Set to current time when todo is created
  - Immutable after creation

**Validation Rules**:
- Title must be 1-200 characters (after trimming)
- Description must be 0-1000 characters (after trimming)
- Status must be one of the allowed values
- Priority must be one of the allowed values
- Each tag must be 1-50 characters (after trimming)
- ID must be positive integer
- Tags list should not contain duplicates

## Entity: TodoManager

**Description**: Manages the collection of todos in memory

**Fields**:
- `todos`: list[Todo] (required)
  - In-memory storage of all todo items
  - Maintains insertion order
- `next_id`: int (required)
  - Auto-increment counter for generating unique IDs
  - Starts at 1, increments with each new todo

**Methods**:
- `add_todo(title: str, description: str = None, priority: str = "Medium", tags: list[str] = [], due_date: datetime = None) -> Todo`
  - Creates new todo with auto-increment ID
  - Sets status to "Pending" by default, priority to "Medium" by default
  - Returns the created Todo object
- `get_all_todos() -> list[Todo]`
  - Returns all todos in the system
  - Returns empty list if no todos exist
- `get_todo_by_id(todo_id: int) -> Todo or None`
  - Finds todo by ID
  - Returns None if not found
- `update_todo(todo_id: int, title: str = None, description: str = None, status: str = None, priority: str = None, tags: list[str] = None, due_date: datetime = None) -> bool`
  - Updates specified fields of a todo
  - Returns True if update successful, False if todo not found
- `delete_todo(todo_id: int) -> bool`
  - Removes todo by ID
  - Returns True if deletion successful, False if todo not found
- `mark_todo_status(todo_id: int, status: str) -> bool`
  - Updates only the status field of a todo
  - Returns True if update successful, False if todo not found
- `search_todos(keyword: str) -> list[Todo]`
  - Searches todos by keyword in title or description
  - Returns list of matching Todo objects
- `filter_todos(status: str = None, priority: str = None, tag: str = None) -> list[Todo]`
  - Filters todos by status, priority, or tag
  - Returns list of matching Todo objects
- `sort_todos(by: str = "id", reverse: bool = False) -> list[Todo]`
  - Sorts todos by various criteria
  - Returns sorted list of Todo objects

**State Transitions**:
- Todo status can transition between "Pending" and "Completed" states
- Todo priority can transition between "Low", "Medium", and "High" states
- Once created, ID and created_at are immutable
- All other fields can be modified through update operations

## Relationships
- TodoManager contains a collection of Todo entities
- Each Todo has a unique ID within the TodoManager's scope
- Tags provide categorization and grouping capabilities for Todo entities