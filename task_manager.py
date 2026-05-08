from storage import load_tasks, save_tasks
from models import Task


def add_task(title):
    tasks = load_tasks()

    task_id = 1
    if tasks:
        task_id = tasks[-1].task_id + 1

    new_task = Task(task_id, title)

    tasks.append(new_task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\nTo-Do List:")
    print("-" * 40)

    for task in tasks:
        print(f"ID: {task.task_id}")
        print(f"Task: {task.title}")
        print(f"Status: {task.status}")
        print("-" * 40)


def update_task(task_id, new_title):
    tasks = load_tasks()

    for task in tasks:
        if task.task_id == task_id:
            task.title = new_title
            save_tasks(tasks)
            print("Task updated!")
            return

    print("Task not found.")


def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task.task_id == task_id:
            task.status = "Completed"
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task not found.")


def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [task for task in tasks if task.task_id != task_id]

    if len(updated_tasks) == len(tasks):
        print("Task not found.")
        return

    save_tasks(updated_tasks)
    print("Task deleted successfully!")