class Task:
    def __init__(self, task_id, title, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.status = status

    def to_text(self):
        return f"{self.task_id}|{self.title}|{self.status}"

    @staticmethod
    def from_text(text):
        task_id, title, status = text.strip().split("|")
        return Task(int(task_id), title, status)
