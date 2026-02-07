import uuid
from lib.utils.file_handler import load_json, save_json

DATA_FILE = "data/users.json"


class User:
    def __init__(self, name, email, id=None, projects=None):
        self.id = id or str(uuid.uuid4())
        self.name = name
        self.email = email
        self.projects = projects or []

    def add_project(self, project_id):
        if project_id not in self.projects:
            self.projects.append(project_id)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": self.projects
        }

    @classmethod
    def all(cls):
        data = load_json(DATA_FILE)
        return [cls(**user) for user in data]

    def save(self):
        users = User.all()
        users = [u for u in users if u.id != self.id]
        users.append(self)
        save_json(DATA_FILE, [u.to_dict() for u in users])

    @classmethod
    def find_by_name(cls, name):
        for user in cls.all():
            if user.name.lower() == name.lower():
                return user
        return None

    def __str__(self):
        return f"{self.name} ({self.email}) — Projects: {len(self.projects)}"
