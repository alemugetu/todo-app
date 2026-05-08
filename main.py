from task_manager import (
    add_task,
    view_tasks,
    update_task,
    complete_task,
    delete_task,
)

from utils import show_menu


def main():
    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            task_id = int(input("Enter task ID: "))
            new_title = input("Enter new title: ")
            update_task(task_id, new_title)

        elif choice == "4":
            task_id = int(input("Enter task ID: "))
            complete_task(task_id)

        elif choice == "5":
            task_id = int(input("Enter task ID: "))
            delete_task(task_id)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()