# In-Memory Todo List Console App

A feature-rich console-based Todo List manager that allows users to create, view, update, and delete todo items with advanced organization features. All data is stored in-memory only (lost on exit).

## Features

- **Core Features:**
  - Add new todo items with title and optional description
  - View all todos in a numbered list
  - Update todo items (title, description, status)
  - Mark todos as completed/pending
  - Delete todo items
  - All data stored in-memory (no persistence)

- **Advanced Features:**
  - **Priorities & Tags/Categories** - Assign levels (high/medium/low) or labels (work/home)
  - **Search & Filter** - Search by keyword; filter by status, priority, or date
  - **Sort Tasks** - Reorder by due date, priority, or alphabetically
  - **Due Dates** - Set optional due dates for tasks
  - **Tags** - Organize tasks with multiple tags for better categorization

## Requirements

- Python 3.10 or higher
- No external dependencies (uses only standard library)

## Setup

1. Clone or download the project
2. Ensure Python 3.10+ is installed
3. No additional setup required

## Usage

Run the application:

```bash
python main.py
```

The application will present an enhanced menu with the following options:
1. Add Todo - Create a new todo item (with priority, tags, due date)
2. View All Todos - Display all existing todo items
3. Update Todo - Modify an existing todo item (including priority, tags, due date)
4. Mark Todo as Completed/Pending - Change status of a todo
5. Delete Todo - Remove a todo item
6. Search Todos - Search todos by keyword in title or description
7. Filter Todos - Filter todos by status, priority, or tag
8. Sort Todos - Sort todos by various criteria (id, title, status, priority, created_at, due_date)
9. Exit - Quit the application

## Project Structure

```
.
├── main.py              # Application entry point
├── todo.py              # Todo and TodoManager classes
├── ui.py                # User interface functions
├── tests/
│   ├── __init__.py
│   ├── test_todo.py     # TodoManager unit tests
│   └── test_ui.py       # UI function tests
├── README.md            # Setup and usage instructions
└── requirements.txt     # Empty file for compatibility
```

## Testing

Run the test suite:

```bash
python -m unittest discover tests/
```

## Architecture

The application follows a modular design with clear separation of concerns:

- **todo.py**: Contains data models (Todo class) and business logic (TodoManager class)
- **ui.py**: Contains user interface functions for display and input handling
- **main.py**: Main application flow and menu navigation

## Design Principles

- Simplicity and Clarity: Straightforward class structure, avoiding unnecessary abstractions
- Code Quality: Following PEP 8, including docstrings, meaningful names
- Language Constraints: Pure Python standard library only, no external dependencies
- Testing: Unit tests with unittest, 90%+ coverage, integration tests
- Error Handling: Input validation and graceful error handling
- User Experience: Clear menu interface with intuitive navigation
- Organization: Advanced features for task management and categorization