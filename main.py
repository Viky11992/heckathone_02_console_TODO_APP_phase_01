#!/usr/bin/env python3
"""
Todo List Console Application
A simple console-based Todo List manager that allows users to create, view, update, and delete todo items.
All data is stored in-memory only (lost on exit).
"""

import sys
from todo import TodoManager
from ui import (
    display_menu, get_user_input, display_add_todo_prompt, display_todos,
    get_todo_input, get_update_input, get_todo_id_input, get_status_choice_input,
    get_delete_todo_input, display_delete_confirmation, display_success_message,
    display_update_success, display_status_change_success, get_search_input,
    get_filter_input, get_sort_input
)


def main():
    """Main application entry point"""
    print("Welcome to the Todo List Console App!")
    todo_manager = TodoManager()

    while True:
        display_menu()
        choice = get_user_input("Enter your choice (1-9): ")

        if choice == "1":
            # Add Todo
            title, description, priority, tags, due_date = get_todo_input()
            if title:  # Only add if title was provided
                todo = todo_manager.add_todo(title, description, priority=priority, tags=tags, due_date=due_date)
                display_success_message(f"Todo added successfully with ID: {todo.id}")

        elif choice == "2":
            # View All Todos
            todos = todo_manager.get_all_todos()
            display_todos(todos)

        elif choice == "3":
            # Update Todo
            todo_id, new_title, new_description, new_status, new_priority, new_tags, new_due_date = get_update_input()
            if todo_manager.update_todo(todo_id, new_title, new_description, new_status, new_priority, new_tags, new_due_date):
                display_update_success(f"Todo {todo_id} updated successfully")
            else:
                print(f"Error: Todo with ID {todo_id} not found")

        elif choice == "4":
            # Mark Todo as Completed/Pending
            todo_id = get_todo_id_input()
            new_status = get_status_choice_input()
            if todo_manager.mark_todo_status(todo_id, new_status):
                display_status_change_success(f"Todo {todo_id} marked as {new_status}")
            else:
                print(f"Error: Todo with ID {todo_id} not found")

        elif choice == "5":
            # Delete Todo
            todo_id = get_todo_id_input()
            # Confirm deletion
            display_delete_confirmation(todo_id)
            confirm = get_user_input("Confirm deletion (y/n): ")
            if confirm.lower() in ['y', 'yes']:
                if todo_manager.delete_todo(todo_id):
                    display_success_message(f"Todo {todo_id} deleted successfully")
                else:
                    print(f"Error: Todo with ID {todo_id} not found")
            else:
                print("Deletion cancelled")

        elif choice == "6":
            # Search Todos
            keyword = get_search_input()
            if keyword:
                results = todo_manager.search_todos(keyword)
                print(f"\n--- Search Results for '{keyword}' ---")
                display_todos(results)
            else:
                print("No keyword provided for search.")

        elif choice == "7":
            # Filter Todos
            status, priority, tag = get_filter_input()
            results = todo_manager.filter_todos(status=status, priority=priority, tag=tag)
            print(f"\n--- Filter Results ---")
            display_todos(results)

        elif choice == "8":
            # Sort Todos
            sort_by, reverse = get_sort_input()
            sorted_todos = todo_manager.sort_todos(by=sort_by, reverse=reverse)
            print(f"\n--- Sorted by {sort_by} {'(Descending)' if reverse else '(Ascending)'} ---")
            display_todos(sorted_todos)

        elif choice == "9":
            # Exit
            print("Thank you for using the Todo List App. Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please enter a number between 1-9.")


if __name__ == "__main__":
    main()