import uuid
from lib.utils.file_handler import load_json, save_json

DATA_FILE = "data/projects.json"


class Project:
    def __init__(self, title, description="", due_date=None, id=None, tasks=None, contributors=None):
        self.id = id or str(uuid.uuid4())
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = tasks or []
        self.contributors = contributors or []

    def add_task(self, task_id):
        if task_id not in self.tasks:
            self.tasks.append(task_id)

    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": self.tasks,
            "contributors": self.contributors
        }

    @classmethod
    def all(cls):
        data = load_json(DATA_FILE)
        return [cls(**proj) for proj in data]

    def save(self):
        projects = Project.all()
        projects = [p for p in projects if p.id != self.id]
        projects.append(self)
        save_json(DATA_FILE, [p.to_dict() for p in projects])

    @classmethod
    def find_by_title(cls, title):
        for project in cls.all():
            if project.title.lower() == title.lower():
                return project
        return None

    def __str__(self):
        return f"{self.title} | Due: {self.due_date or 'N/A'} | Tasks: {len(self.tasks)}"
