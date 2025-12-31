# Quickstart Guide: In-Memory Todo List Console App

## Prerequisites
- Python 3.10 or higher
- No external dependencies required

## Setup
1. Clone or download the project
2. Navigate to the project directory
3. Ensure all project files are present (main.py, todo.py, ui.py)

## Running the Application
```bash
python main.py
```

## Basic Usage
1. The application starts with a main menu showing numbered options
2. Enter the number corresponding to your desired action
3. Follow the prompts to provide required information
4. The application will confirm successful operations

## Available Commands
- `1` - Add Todo: Create a new todo item (with title, description, priority, tags, due date)
- `2` - View All Todos: Display all existing todo items
- `3` - Update Todo: Modify an existing todo item (title, description, status, priority, tags, due date)
- `4` - Mark Todo as Completed/Pending: Change status of a todo
- `5` - Delete Todo: Remove a todo item
- `6` - Search Todos: Search todos by keyword in title or description
- `7` - Filter Todos: Filter todos by status, priority, or tag
- `8` - Sort Todos: Sort todos by various criteria (ID, title, status, priority, creation date, due date)
- `9` - Exit: Quit the application

## Example Workflow
1. Start the app: `python main.py`
2. Select "1" to add a todo
3. Enter a title (e.g., "Complete project"), description, priority (High/Medium/Low), tags (comma-separated), and due date (YYYY-MM-DD)
4. Select "2" to view all todos and see your new item
5. Select "6" to search for specific todos by keyword
6. Select "7" to filter todos by status, priority, or tag
7. Select "8" to sort todos by various criteria

## Advanced Features
- **Priorities**: Assign Low, Medium, or High priority to todos
- **Tags**: Add multiple tags for categorization (e.g., work, personal, urgent)
- **Due Dates**: Set optional due dates for tasks
- **Search**: Find todos by keyword in title or description
- **Filter**: Show only todos matching specific criteria
- **Sort**: Organize todos by various attributes

## Error Handling
- Invalid inputs will show helpful error messages
- Non-existent todo IDs will display appropriate warnings
- Invalid date formats will be handled gracefully
- The application will continue running after errors

## Testing
Run the test suite with:
```bash
python -m unittest discover tests/
```