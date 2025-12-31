"""
User Interface Functions
This module contains all UI-related functions for the Todo List application
including menu display, input handling, and output formatting.
"""
from typing import Tuple, Optional, List
from datetime import datetime
from todo import Todo


def display_menu():
    """
    Display the main menu options to the user
    """
    print("\n" + "="*50)
    print("TODO LIST APPLICATION")
    print("="*50)
    print("1. Add Todo")
    print("2. View All Todos")
    print("3. Update Todo")
    print("4. Mark Todo as Completed/Pending")
    print("5. Delete Todo")
    print("6. Search Todos")
    print("7. Filter Todos")
    print("8. Sort Todos")
    print("9. Exit")
    print("-"*50)


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a given prompt

    Args:
        prompt: The prompt to display to the user

    Returns:
        The user's input as a string
    """
    return input(prompt).strip()


def display_add_todo_prompt() -> Tuple[str, Optional[str], str, Optional[List[str]], Optional[datetime]]:
    """
    Prompt the user for todo title, description, priority, tags, and due date

    Returns:
        A tuple containing (title, description, priority, tags, due_date)
    """
    print("\n--- Add New Todo ---")
    title = input("Enter title: ").strip()
    description_input = input("Enter description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None

    # Get priority
    while True:
        priority_input = input("Enter priority (Low/Medium/High, default: Medium): ").strip()
        if not priority_input:
            priority = "Medium"
            break
        elif priority_input.lower() in ["low", "medium", "high"]:
            priority = priority_input.title()
            break
        else:
            print("Please enter 'Low', 'Medium', or 'High'")

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional, press Enter to skip): ").strip()
    tags = []
    if tags_input:
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]

    # Get due date (optional)
    due_date_input = input("Enter due date (YYYY-MM-DD, optional, press Enter to skip): ").strip()
    due_date = None
    if due_date_input:
        try:
            from datetime import datetime
            due_date = datetime.strptime(due_date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Due date will be set to None.")
            due_date = None

    return title, description, priority, tags, due_date


def get_todo_input() -> Tuple[str, Optional[str], str, Optional[List[str]], Optional[datetime]]:
    """
    Get todo details from user

    Returns:
        A tuple containing (title, description, priority, tags, due_date)
    """
    return display_add_todo_prompt()




def display_success_message(message: str):
    """
    Display a success message to the user

    Args:
        message: The success message to display
    """
    print(f"\n✓ {message}")


def display_update_prompt() -> Tuple[int, Optional[str], Optional[str], Optional[str], Optional[str], Optional[List[str]], Optional[datetime]]:
    """
    Prompt the user for todo update information

    Returns:
        A tuple containing (todo_id, new_title, new_description, new_status, new_priority, new_tags, new_due_date)
    """
    print("\n--- Update Todo ---")
    try:
        todo_id = int(input("Enter Todo ID to update: ").strip())
    except ValueError:
        print("Error: Please enter a valid number for Todo ID")
        return 0, None, None, None, None, None, None

    print("Enter new values (press Enter to keep current value):")
    new_title_input = input(f"New title: ").strip()
    new_title = new_title_input if new_title_input else None

    new_description_input = input(f"New description: ").strip()
    new_description = new_description_input if new_description_input else None

    new_status_input = input(f"New status (Pending/Completed): ").strip().title()
    new_status = new_status_input if new_status_input in ["Pending", "Completed"] else None

    new_priority_input = input(f"New priority (Low/Medium/High): ").strip().title()
    new_priority = new_priority_input if new_priority_input in ["Low", "Medium", "High"] else None

    new_tags_input = input(f"New tags (comma-separated): ").strip()
    new_tags = [tag.strip() for tag in new_tags_input.split(",")] if new_tags_input else None

    new_due_date_input = input(f"New due date (YYYY-MM-DD): ").strip()
    new_due_date = None
    if new_due_date_input:
        try:
            from datetime import datetime
            new_due_date = datetime.strptime(new_due_date_input, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Due date will be set to None.")
            new_due_date = None

    return todo_id, new_title, new_description, new_status, new_priority, new_tags, new_due_date


def get_update_input() -> Tuple[int, Optional[str], Optional[str], Optional[str], Optional[str], Optional[List[str]], Optional[datetime]]:
    """
    Get update information from user

    Returns:
        A tuple containing (todo_id, new_title, new_description, new_status, new_priority, new_tags, new_due_date)
    """
    return display_update_prompt()




def display_update_success(message: str):
    """
    Display an update success message to the user

    Args:
        message: The update success message to display
    """
    print(f"\n✓ {message}")


def get_todo_id_input() -> int:
    """
    Get todo ID from user

    Returns:
        The todo ID as an integer
    """
    print("\n--- Select Todo ---")
    try:
        todo_id = int(input("Enter Todo ID: ").strip())
        return todo_id
    except ValueError:
        print("Error: Please enter a valid number for Todo ID")
        return 0


def get_status_choice_input() -> str:
    """
    Get desired status from user

    Returns:
        The status choice ("Pending" or "Completed")
    """
    print("\n--- Select Status ---")
    while True:
        status = input("Enter status (Pending/Completed): ").strip().title()
        if status in ["Pending", "Completed"]:
            return status
        else:
            print("Error: Please enter 'Pending' or 'Completed'")


def display_status_change_prompt() -> Tuple[int, str]:
    """
    Prompt the user for todo ID and status change

    Returns:
        A tuple containing (todo_id, new_status)
    """
    todo_id = get_todo_id_input()
    if todo_id == 0:
        return 0, ""

    new_status = get_status_choice_input()
    return todo_id, new_status


def display_status_change_success(message: str):
    """
    Display a status change success message to the user

    Args:
        message: The status change success message to display
    """
    print(f"\n✓ {message}")


def display_delete_confirmation(todo_id: int):
    """
    Display delete confirmation message

    Args:
        todo_id: The ID of the todo to be deleted
    """
    print(f"\n--- Confirm Deletion ---")
    print(f"Are you sure you want to delete Todo #{todo_id}?")


def get_delete_todo_input() -> int:
    """
    Get todo ID for deletion from user

    Returns:
        The todo ID as an integer
    """
    print("\n--- Delete Todo ---")
    try:
        todo_id = int(input("Enter Todo ID to delete: ").strip())
        return todo_id
    except ValueError:
        print("Error: Please enter a valid number for Todo ID")
        return 0


def display_delete_success(message: str):
    """
    Display a delete success message to the user

    Args:
        message: The delete success message to display
    """
    print(f"\n✓ {message}")


def format_todo_display(todo: Todo) -> str:
    """
    Format a single todo for display

    Args:
        todo: The Todo object to format

    Returns:
        Formatted string representation of the todo
    """
    description_text = todo.description if todo.description else "No description"
    tags_text = ", ".join(todo.tags) if todo.tags else "No tags"
    due_date_text = todo.due_date.strftime("%Y-%m-%d") if todo.due_date else "No due date"

    return f"{todo.id}. [{todo.status}] {todo.priority} - {todo.title}\n" \
           f"   Description: {description_text}\n" \
           f"   Tags: {tags_text}\n" \
           f"   Due: {due_date_text}\n"


def display_todos(todos: list):
    """
    Display all todos in a numbered list

    Args:
        todos: List of Todo objects to display
    """
    print("\n--- All Todos ---")
    if not todos:
        print("No todos found.")
        return

    for todo in todos:
        print(format_todo_display(todo))


def display_search_prompt() -> str:
    """
    Prompt the user for search keyword

    Returns:
        The search keyword
    """
    print("\n--- Search Todos ---")
    keyword = input("Enter keyword to search: ").strip()
    return keyword


def get_search_input() -> str:
    """
    Get search keyword from user

    Returns:
        The search keyword
    """
    return display_search_prompt()


def display_filter_prompt() -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """
    Prompt the user for filter criteria

    Returns:
        A tuple containing (status, priority, tag)
    """
    print("\n--- Filter Todos ---")
    print("Leave empty to skip filtering by that criteria")

    status = input("Filter by status (Pending/Completed, empty to skip): ").strip()
    if status and status.lower() not in ["pending", "completed"]:
        print("Invalid status. Skipping status filter.")
        status = None
    elif status:
        status = status.title()

    priority = input("Filter by priority (Low/Medium/High, empty to skip): ").strip()
    if priority and priority.lower() not in ["low", "medium", "high"]:
        print("Invalid priority. Skipping priority filter.")
        priority = None
    elif priority:
        priority = priority.title()

    tag = input("Filter by tag (exact match, empty to skip): ").strip()
    if tag == "":
        tag = None

    return status, priority, tag


def get_filter_input() -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """
    Get filter criteria from user

    Returns:
        A tuple containing (status, priority, tag)
    """
    return display_filter_prompt()


def display_sort_prompt() -> Tuple[str, bool]:
    """
    Prompt the user for sort criteria

    Returns:
        A tuple containing (sort_by, reverse_order)
    """
    print("\n--- Sort Todos ---")
    print("Sort by: id, title, status, priority, created_at, due_date")
    sort_by = input("Enter sort criteria (default: id): ").strip()
    if not sort_by:
        sort_by = "id"
    elif sort_by.lower() not in ["id", "title", "status", "priority", "created_at", "due_date"]:
        print("Invalid sort criteria. Defaulting to 'id'.")
        sort_by = "id"
    else:
        sort_by = sort_by.lower()

    reverse_input = input("Sort in descending order? (y/n, default: n): ").strip().lower()
    reverse = reverse_input in ['y', 'yes']

    return sort_by, reverse


def get_sort_input() -> Tuple[str, bool]:
    """
    Get sort criteria from user

    Returns:
        A tuple containing (sort_by, reverse_order)
    """
    return display_sort_prompt()