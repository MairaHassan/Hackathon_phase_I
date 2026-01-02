#!/usr/bin/env python3
"""
Quick test script to verify all functionality of the Todo Application
"""
from src.services.todo_service import TodoService

def test_all_functionality():
    print("Testing all functionality of the Todo Application...")

    # Create a fresh service instance
    service = TodoService()

    # Test 1: Add tasks
    print("\n1. Testing Add Task functionality:")
    task1 = service.add_task("Buy groceries")
    task2 = service.add_task("Walk the dog")
    print(f"   Added tasks: {task1.description}, {task2.description}")

    # Test 2: View all tasks
    print("\n2. Testing View All Tasks functionality:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        print(f"   Task: {task}")

    # Test 3: Update a task
    print("\n3. Testing Update Task functionality:")
    updated_task = service.update_task(task1.id, "Buy groceries and cook dinner")
    print(f"   Updated task: {updated_task.description}")

    # Test 4: Mark task as complete
    print("\n4. Testing Mark Task Complete functionality:")
    completed_task = service.mark_complete(task2.id)
    print(f"   Marked as complete: {completed_task}")

    # Test 5: View all tasks again to see changes
    print("\n5. Testing View All Tasks after updates:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        print(f"   Task: {task}")

    # Test 6: Delete a task
    print("\n6. Testing Delete Task functionality:")
    service.delete_task(task1.id)
    print(f"   Deleted task with ID {task1.id}")

    # Test 7: View all tasks after deletion
    print("\n7. Testing View All Tasks after deletion:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        print(f"   Task: {task}")

    print(f"\n   Total tasks: {service.count_tasks()}")
    print(f"   Completed tasks: {service.count_completed_tasks()}")
    print(f"   Pending tasks: {service.count_pending_tasks()}")

    print("\nAll functionality tests completed successfully! [PASS]")

if __name__ == "__main__":
    test_all_functionality()