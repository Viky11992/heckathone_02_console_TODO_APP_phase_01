"""
Unit tests for Todo and TodoManager classes
"""
import unittest
from datetime import datetime
from todo import Todo, TodoManager


class TestTodo(unittest.TestCase):
    """Test cases for the Todo class"""

    def test_todo_creation_valid(self):
        """Test creating a valid Todo item"""
        todo = Todo(1, "Test Title", "Test Description", "Pending")
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Title")
        self.assertEqual(todo.description, "Test Description")
        self.assertEqual(todo.status, "Pending")
        self.assertIsInstance(todo.created_at, datetime)

    def test_todo_creation_defaults(self):
        """Test creating a Todo with default values"""
        todo = Todo(1, "Test Title")
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Title")
        self.assertIsNone(todo.description)
        self.assertEqual(todo.status, "Pending")

    def test_todo_title_validation(self):
        """Test Todo title validation"""
        # Test valid title
        todo = Todo(1, "Valid Title")
        self.assertEqual(todo.title, "Valid Title")

        # Test empty title
        with self.assertRaises(ValueError):
            Todo(1, "")

        # Test whitespace-only title
        with self.assertRaises(ValueError):
            Todo(1, "   ")

    def test_todo_title_length_limit(self):
        """Test Todo title length validation"""
        # Test title at limit
        long_title = "A" * 200
        todo = Todo(1, long_title)
        self.assertEqual(todo.title, long_title)

        # Test title exceeding limit
        with self.assertRaises(ValueError):
            Todo(1, "A" * 201)

    def test_todo_description_length_limit(self):
        """Test Todo description length validation"""
        # Test description at limit
        long_description = "A" * 1000
        todo = Todo(1, "Test", long_description)
        self.assertEqual(todo.description, long_description)

        # Test description exceeding limit
        with self.assertRaises(ValueError):
            Todo(1, "Test", "A" * 1001)

    def test_todo_status_validation(self):
        """Test Todo status validation"""
        # Test valid statuses
        todo_pending = Todo(1, "Test", status="Pending")
        self.assertEqual(todo_pending.status, "Pending")

        todo_completed = Todo(1, "Test", status="Completed")
        self.assertEqual(todo_completed.status, "Completed")

        # Test invalid status
        with self.assertRaises(ValueError):
            Todo(1, "Test", status="Invalid")

    def test_todo_update(self):
        """Test updating Todo fields"""
        todo = Todo(1, "Original Title", "Original Description", "Pending")

        # Update all fields
        todo.update("New Title", "New Description", "Completed")
        self.assertEqual(todo.title, "New Title")
        self.assertEqual(todo.description, "New Description")
        self.assertEqual(todo.status, "Completed")

        # Update individual fields
        todo.update(title="Updated Title")
        self.assertEqual(todo.title, "Updated Title")

        todo.update(description="Updated Description")
        self.assertEqual(todo.description, "Updated Description")

        todo.update(status="Pending")
        self.assertEqual(todo.status, "Pending")


class TestTodoManager(unittest.TestCase):
    """Test cases for the TodoManager class"""

    def setUp(self):
        """Set up a fresh TodoManager for each test"""
        self.manager = TodoManager()

    def test_add_todo(self):
        """Test adding a todo"""
        todo = self.manager.add_todo("Test Title", "Test Description")
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Title")
        self.assertEqual(todo.description, "Test Description")
        self.assertEqual(todo.status, "Pending")
        self.assertEqual(len(self.manager.todos), 1)

    def test_add_todo_defaults(self):
        """Test adding a todo with default values"""
        todo = self.manager.add_todo("Test Title")
        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Title")
        self.assertIsNone(todo.description)
        self.assertEqual(todo.status, "Pending")

    def test_add_todo_auto_increment(self):
        """Test that IDs are auto-incremented"""
        todo1 = self.manager.add_todo("First")
        todo2 = self.manager.add_todo("Second")
        todo3 = self.manager.add_todo("Third")

        self.assertEqual(todo1.id, 1)
        self.assertEqual(todo2.id, 2)
        self.assertEqual(todo3.id, 3)

    def test_get_all_todos(self):
        """Test getting all todos"""
        todo1 = self.manager.add_todo("First")
        todo2 = self.manager.add_todo("Second")

        todos = self.manager.get_all_todos()
        self.assertEqual(len(todos), 2)
        self.assertIn(todo1, todos)
        self.assertIn(todo2, todos)

    def test_get_todo_by_id(self):
        """Test getting a todo by ID"""
        todo1 = self.manager.add_todo("First")
        todo2 = self.manager.add_todo("Second")

        # Test existing todo
        found_todo = self.manager.get_todo_by_id(1)
        self.assertEqual(found_todo, todo1)

        found_todo = self.manager.get_todo_by_id(2)
        self.assertEqual(found_todo, todo2)

        # Test non-existing todo
        not_found = self.manager.get_todo_by_id(999)
        self.assertIsNone(not_found)

    def test_update_todo(self):
        """Test updating a todo"""
        todo = self.manager.add_todo("Original Title", "Original Description", "Pending")

        # Update all fields
        result = self.manager.update_todo(1, "New Title", "New Description", "Completed")
        self.assertTrue(result)

        updated_todo = self.manager.get_todo_by_id(1)
        self.assertEqual(updated_todo.title, "New Title")
        self.assertEqual(updated_todo.description, "New Description")
        self.assertEqual(updated_todo.status, "Completed")

    def test_update_todo_partial(self):
        """Test partial updates"""
        todo = self.manager.add_todo("Original Title", "Original Description", "Pending")

        # Update only title
        result = self.manager.update_todo(1, title="New Title")
        self.assertTrue(result)

        updated_todo = self.manager.get_todo_by_id(1)
        self.assertEqual(updated_todo.title, "New Title")
        self.assertEqual(updated_todo.description, "Original Description")
        self.assertEqual(updated_todo.status, "Pending")

    def test_update_todo_not_found(self):
        """Test updating a non-existing todo"""
        result = self.manager.update_todo(999, "New Title")
        self.assertFalse(result)

    def test_delete_todo(self):
        """Test deleting a todo"""
        todo1 = self.manager.add_todo("First")
        todo2 = self.manager.add_todo("Second")

        # Delete first todo
        result = self.manager.delete_todo(1)
        self.assertTrue(result)
        self.assertEqual(len(self.manager.todos), 1)

        # Verify first todo is gone and second still exists
        remaining_todo = self.manager.get_todo_by_id(2)
        self.assertEqual(remaining_todo, todo2)

        # Verify first todo is not accessible
        deleted_todo = self.manager.get_todo_by_id(1)
        self.assertIsNone(deleted_todo)

    def test_delete_todo_not_found(self):
        """Test deleting a non-existing todo"""
        result = self.manager.delete_todo(999)
        self.assertFalse(result)

    def test_mark_todo_status(self):
        """Test marking todo status"""
        todo = self.manager.add_todo("Test", None, "Pending")

        # Change to completed
        result = self.manager.mark_todo_status(1, "Completed")
        self.assertTrue(result)

        updated_todo = self.manager.get_todo_by_id(1)
        self.assertEqual(updated_todo.status, "Completed")

        # Change back to pending
        result = self.manager.mark_todo_status(1, "Pending")
        self.assertTrue(result)

        updated_todo = self.manager.get_todo_by_id(1)
        self.assertEqual(updated_todo.status, "Pending")

    def test_mark_todo_status_invalid(self):
        """Test marking todo with invalid status"""
        todo = self.manager.add_todo("Test")

        with self.assertRaises(ValueError):
            self.manager.mark_todo_status(1, "Invalid")

    def test_mark_todo_status_not_found(self):
        """Test marking status of non-existing todo"""
        result = self.manager.mark_todo_status(999, "Completed")
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()