from models import Task

FILE_NAME = "tasks.txt"


def load_tasks():
    tasks = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                if line.strip():
                    tasks.append(Task.from_text(line))
    except FileNotFoundError:
        open(FILE_NAME, "w").close()

    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task.to_text() + "\n")