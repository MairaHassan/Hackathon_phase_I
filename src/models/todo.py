"""
Task data model and TaskList collection for the In-Memory Python Console Todo Application.

This module defines the core data structures for the todo application:
- Task: Represents a single todo item with an ID, description, and completion status
- TaskList: Collection of Task objects managed in memory
- Error classes for handling various error conditions
"""

from typing import List, Optional


class NotFoundError(Exception):
    """Raised when a requested task is not found in the collection."""
    pass


class ValidationError(Exception):
    """Raised when input validation fails."""
    pass


class Task:
    """
    Represents a single todo item with an ID, description, and completion status.

    Attributes:
        id (int): Unique identifier for the task
        description (str): The task description/title
        completed (bool): Whether the task is completed or not
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): The task description/title
            completed (bool): Whether the task is completed (default: False)

        Raises:
            ValidationError: If description is empty
        """
        if not description or not description.strip():
            raise ValidationError("Task description cannot be empty")

        self.id = task_id
        self.description = description.strip()
        self.completed = completed

    def __str__(self) -> str:
        """Return string representation of the task."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}. {self.description}"

    def __repr__(self) -> str:
        """Return detailed string representation of the task."""
        return f"Task(id={self.id}, description='{self.description}', completed={self.completed})"


class TaskList:
    """
    Collection of Task objects managed in memory.

    Attributes:
        tasks (list): Collection of Task objects
        next_id (int): Counter for generating unique IDs for new tasks
    """

    def __init__(self):
        """Initialize an empty TaskList with ID counter starting at 1."""
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, description: str) -> Task:
        """
        Creates new task with unique ID and pending status.

        Args:
            description (str): The task description

        Returns:
            Task: The newly created Task object

        Raises:
            ValidationError: If description is empty
        """
        if not description or not description.strip():
            raise ValidationError("Task description cannot be empty")

        task = Task(self.next_id, description, completed=False)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks in the collection.

        Returns:
            List[Task]: List of all Task objects in the collection
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Returns specific task by ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The Task object with the specified ID

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise NotFoundError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, new_description: str) -> Task:
        """
        Updates task description.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
            ValidationError: If new description is empty
        """
        if not new_description or not new_description.strip():
            raise ValidationError("Task description cannot be empty")

        task = self.get_task_by_id(task_id)
        task.description = new_description.strip()
        return task

    def mark_complete(self, task_id: int) -> Task:
        """
        Sets task status to completed.

        Args:
            task_id (int): The ID of the task to mark as complete

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = True
        return task

    def mark_pending(self, task_id: int) -> Task:
        """
        Sets task status to pending.

        Args:
            task_id (int): The ID of the task to mark as pending

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = False
        return task

    def delete_task(self, task_id: int) -> None:
        """
        Removes task from collection.

        Args:
            task_id (int): The ID of the task to delete

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        self.tasks.remove(task)

    def count(self) -> int:
        """
        Returns number of tasks in collection.

        Returns:
            int: The number of tasks in the collection
        """
        return len(self.tasks)

    def count_completed(self) -> int:
        """
        Returns number of completed tasks.

        Returns:
            int: The number of completed tasks in the collection
        """
        return sum(1 for task in self.tasks if task.completed)

    def count_pending(self) -> int:
        """
        Returns number of pending tasks.

        Returns:
            int: The number of pending tasks in the collection
        """
        return sum(1 for task in self.tasks if not task.completed)