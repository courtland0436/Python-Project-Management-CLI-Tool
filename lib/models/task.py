import uuid
from lib.utils.file_handler import load_json, save_json

DATA_FILE = "data/tasks.json"


class Task:
    def __init__(self, title, status="pending", assigned_to=None, id=None):
        self.id = id or str(uuid.uuid4())
        self.title = title
        self.status = status
        self.assigned_to = assigned_to or []

    def mark_complete(self):
        self.status = "completed"

    def assign_user(self, user_id):
        if user_id not in self.assigned_to:
            self.assigned_to.append(user_id)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def all(cls):
        data = load_json(DATA_FILE)
        return [cls(**task) for task in data]

    def save(self):
        tasks = Task.all()
        tasks = [t for t in tasks if t.id != self.id]
        tasks.append(self)
        save_json(DATA_FILE, [t.to_dict() for t in tasks])

    @classmethod
    def find_by_title(cls, title):
        for task in cls.all():
            if task.title.lower() == title.lower():
                return task
        return None

    def __str__(self):
        return f"{self.title} | Status: {self.status} | Assigned Users: {len(self.assigned_to)}"
