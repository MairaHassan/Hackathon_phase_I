"""
TodoService for the In-Memory Python Console Todo Application.

This module implements the core business logic for todo operations using the Task and TaskList models.
"""

from typing import List
from src.models.todo import Task, TaskList, NotFoundError, ValidationError


class TodoService:
    """
    Core business logic for todo operations.

    This service manages all todo operations using an in-memory TaskList.
    """

    def __init__(self):
        """Initialize the TodoService with an empty TaskList."""
        self.task_list = TaskList()

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the task list.

        Args:
            description (str): The description of the task to add

        Returns:
            Task: The newly created Task object

        Raises:
            ValidationError: If description is empty
        """
        # Input validation for add_task
        if not description or not description.strip():
            raise ValidationError("Task description cannot be empty")

        return self.task_list.add_task(description)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks from the task list.

        Returns:
            List[Task]: List of all Task objects in the task list
        """
        return self.task_list.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The Task object with the specified ID

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        return self.task_list.get_task_by_id(task_id)

    def update_task(self, task_id: int, new_description: str) -> Task:
        """
        Update the description of an existing task.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
            ValidationError: If new description is empty
        """
        return self.task_list.update_task(task_id, new_description)

    def mark_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id (int): The ID of the task to mark as complete

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        return self.task_list.mark_complete(task_id)

    def mark_pending(self, task_id: int) -> Task:
        """
        Mark a task as pending.

        Args:
            task_id (int): The ID of the task to mark as pending

        Returns:
            Task: The updated Task object

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        return self.task_list.mark_pending(task_id)

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task from the task list.

        Args:
            task_id (int): The ID of the task to delete

        Raises:
            NotFoundError: If no task with the given ID exists
        """
        self.task_list.delete_task(task_id)

    def count_tasks(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            int: The total number of tasks in the task list
        """
        return self.task_list.count()

    def count_completed_tasks(self) -> int:
        """
        Get the number of completed tasks.

        Returns:
            int: The number of completed tasks in the task list
        """
        return self.task_list.count_completed()

    def count_pending_tasks(self) -> int:
        """
        Get the number of pending tasks.

        Returns:
            int: The number of pending tasks in the task list
        """
        return self.task_list.count_pending()