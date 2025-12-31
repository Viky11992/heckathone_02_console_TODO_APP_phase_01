"""
Todo List Data Models
This module contains the data models for the Todo List application including
the Todo class and TodoManager class for handling business logic.
"""
from datetime import datetime
from typing import List, Optional, Union


class Todo:
    """
    Represents a single todo item in the system
    """

    def __init__(self, id: int, title: str, description: Optional[str] = None,
                 status: str = "Pending", created_at: datetime = None,
                 priority: str = "Medium", tags: Optional[List[str]] = None,
                 due_date: Optional[datetime] = None):
        """
        Initialize a Todo item

        Args:
            id: Unique identifier for the todo
            title: Title of the todo (required, max 200 characters)
            description: Optional description (max 1000 characters)
            status: Status of the todo ("Pending" or "Completed")
            created_at: Timestamp when the todo was created
            priority: Priority level ("Low", "Medium", "High")
            tags: List of tags/categories for the todo
            due_date: Optional due date for the todo
        """
        self.id = id
        self.title = self._validate_and_trim(title, "title", 200)
        self.description = self._validate_and_trim(description, "description", 1000) if description else None
        self.status = self._validate_status(status)
        self.created_at = created_at or datetime.now()
        self.priority = self._validate_priority(priority)
        self.tags = self._validate_tags(tags) if tags else []
        self.due_date = due_date

    def _validate_priority(self, priority: str) -> str:
        """
        Validate the priority field

        Args:
            priority: Priority value to validate

        Returns:
            Validated priority value
        """
        if priority not in ["Low", "Medium", "High"]:
            raise ValueError("Priority must be 'Low', 'Medium', or 'High'")
        return priority

    def _validate_tags(self, tags: List[str]) -> List[str]:
        """
        Validate the tags list

        Args:
            tags: List of tags to validate

        Returns:
            Validated list of tags
        """
        if not isinstance(tags, list):
            raise ValueError("Tags must be a list of strings")

        validated_tags = []
        for tag in tags:
            if not isinstance(tag, str):
                raise ValueError("Each tag must be a string")
            if tag.strip():
                validated_tag = self._validate_and_trim(tag.strip(), "tag", 50)
                if validated_tag not in validated_tags:  # Avoid duplicates
                    validated_tags.append(validated_tag)

        return validated_tags

    def _validate_and_trim(self, text: str, field_name: str, max_length: int) -> str:
        """
        Validate and trim text fields

        Args:
            text: Text to validate and trim
            field_name: Name of the field for error messages
            max_length: Maximum allowed length

        Returns:
            Validated and trimmed text
        """
        if text is None:
            return text

        # Convert to string and strip whitespace
        text = str(text).strip()

        # Validate length
        if field_name == "title" and len(text) == 0:
            raise ValueError("Title cannot be empty or whitespace only")

        if len(text) > max_length:
            raise ValueError(f"{field_name.capitalize()} must be {max_length} characters or less")

        return text

    def _validate_status(self, status: str) -> str:
        """
        Validate the status field

        Args:
            status: Status value to validate

        Returns:
            Validated status value
        """
        if status not in ["Pending", "Completed"]:
            raise ValueError("Status must be either 'Pending' or 'Completed'")
        return status

    def update(self, title: Optional[str] = None, description: Optional[str] = None,
               status: Optional[str] = None, priority: Optional[str] = None,
               tags: Optional[List[str]] = None, due_date: Optional[datetime] = None):
        """
        Update the todo item with new values

        Args:
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)
            priority: New priority (optional)
            tags: New tags list (optional)
            due_date: New due date (optional)
        """
        if title is not None:
            self.title = self._validate_and_trim(title, "title", 200)
        if description is not None:
            self.description = self._validate_and_trim(description, "description", 1000) if description else None
        if status is not None:
            self.status = self._validate_status(status)
        if priority is not None:
            self.priority = self._validate_priority(priority)
        if tags is not None:
            self.tags = self._validate_tags(tags)
        if due_date is not None:
            self.due_date = due_date


class TodoManager:
    """
    Manages the collection of todos in memory
    """

    def __init__(self):
        """
        Initialize the TodoManager with an empty list of todos and ID counter
        """
        self.todos = []  # List to store all todo items
        self.next_id = 1  # Auto-increment counter for generating unique IDs

    def add_todo(self, title: str, description: Optional[str] = None, status: str = "Pending",
                 priority: str = "Medium", tags: Optional[List[str]] = None,
                 due_date: Optional[datetime] = None) -> Todo:
        """
        Create new todo with auto-increment ID and default status

        Args:
            title: Title of the new todo
            description: Optional description of the new todo
            status: Status of the todo ("Pending" or "Completed"), defaults to "Pending"
            priority: Priority level ("Low", "Medium", "High"), defaults to "Medium"
            tags: List of tags/categories for the todo
            due_date: Optional due date for the todo

        Returns:
            The created Todo object
        """
        # Validate inputs
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Create new todo with auto-increment ID
        new_todo = Todo(
            id=self.next_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            tags=tags,
            due_date=due_date
        )

        # Add to list and increment ID counter
        self.todos.append(new_todo)
        self.next_id += 1

        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Returns all todos in the system

        Returns:
            List of all Todo objects
        """
        return self.todos

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Find todo by ID

        Args:
            todo_id: ID of the todo to find

        Returns:
            Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def update_todo(self, todo_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, status: Optional[str] = None,
                    priority: Optional[str] = None, tags: Optional[List[str]] = None,
                    due_date: Optional[datetime] = None) -> bool:
        """
        Update specified fields of a todo

        Args:
            todo_id: ID of the todo to update
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)
            priority: New priority (optional)
            tags: New tags list (optional)
            due_date: New due date (optional)

        Returns:
            True if update successful, False if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo is None:
            return False

        # Update the todo with provided values
        todo.update(title=title, description=description, status=status,
                   priority=priority, tags=tags, due_date=due_date)
        return True

    def delete_todo(self, todo_id: int) -> bool:
        """
        Remove todo by ID

        Args:
            todo_id: ID of the todo to delete

        Returns:
            True if deletion successful, False if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo is None:
            return False

        self.todos.remove(todo)
        return True

    def mark_todo_status(self, todo_id: int, status: str) -> bool:
        """
        Update only the status field of a todo

        Args:
            todo_id: ID of the todo to update
            status: New status ("Pending" or "Completed")

        Returns:
            True if update successful, False if todo not found
        """
        todo = self.get_todo_by_id(todo_id)
        if todo is None:
            return False

        # Validate status
        if status not in ["Pending", "Completed"]:
            raise ValueError("Status must be either 'Pending' or 'Completed'")

        todo.status = status
        return True

    def search_todos(self, keyword: str) -> List[Todo]:
        """
        Search todos by keyword in title or description

        Args:
            keyword: Keyword to search for

        Returns:
            List of todos that match the keyword
        """
        keyword_lower = keyword.lower().strip()
        if not keyword_lower:
            return []

        matching_todos = []
        for todo in self.todos:
            # Check if keyword is in title or description
            if keyword_lower in todo.title.lower():
                matching_todos.append(todo)
            elif todo.description and keyword_lower in todo.description.lower():
                matching_todos.append(todo)

        return matching_todos

    def filter_todos(self, status: Optional[str] = None, priority: Optional[str] = None,
                     tag: Optional[str] = None) -> List[Todo]:
        """
        Filter todos by status, priority, or tag

        Args:
            status: Filter by status ("Pending", "Completed")
            priority: Filter by priority ("Low", "Medium", "High")
            tag: Filter by tag

        Returns:
            List of todos that match the filter criteria
        """
        filtered_todos = self.todos

        if status:
            status_lower = status.lower()
            filtered_todos = [todo for todo in filtered_todos
                             if todo.status.lower() == status_lower]

        if priority:
            priority_lower = priority.lower()
            filtered_todos = [todo for todo in filtered_todos
                             if todo.priority.lower() == priority_lower]

        if tag:
            tag_lower = tag.lower().strip()
            filtered_todos = [todo for todo in filtered_todos
                             if any(tag_lower == t.lower() for t in todo.tags)]

        return filtered_todos

    def sort_todos(self, by: str = "id", reverse: bool = False) -> List[Todo]:
        """
        Sort todos by various criteria

        Args:
            by: Sort by "id", "title", "status", "priority", "created_at", "due_date"
            reverse: Sort in descending order if True, ascending if False

        Returns:
            List of todos sorted by the specified criteria
        """
        if by == "id":
            return sorted(self.todos, key=lambda todo: todo.id, reverse=reverse)
        elif by == "title":
            return sorted(self.todos, key=lambda todo: todo.title.lower(), reverse=reverse)
        elif by == "status":
            return sorted(self.todos, key=lambda todo: todo.status, reverse=reverse)
        elif by == "priority":
            # Define priority order for sorting
            priority_order = {"High": 0, "Medium": 1, "Low": 2}
            return sorted(self.todos, key=lambda todo: priority_order[todo.priority], reverse=reverse)
        elif by == "created_at":
            return sorted(self.todos, key=lambda todo: todo.created_at, reverse=reverse)
        elif by == "due_date":
            # Sort by due date, with None dates at the end
            return sorted(self.todos, key=lambda todo: (todo.due_date is None, todo.due_date), reverse=reverse)
        else:
            # Default to sorting by ID
            return sorted(self.todos, key=lambda todo: todo.id, reverse=reverse)