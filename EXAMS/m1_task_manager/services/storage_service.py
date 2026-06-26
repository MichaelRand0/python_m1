from pathlib import Path
from models import Task
import json

class StorageService:
    def __init__(self):
        self.path = Path("EXAMS/m1_task_manager/storage/storage.json")
    
    def load(self) -> list[Task]:
        with self.path.open("r") as f:
            content = f.read()
            data_dict: list[dict] = json.loads(content) if content else []
            data = [Task.from_dict(task) for task in data_dict]
            return data
    
    def save(self, data: list[Task]) -> bool:
        with self.path.open("w") as f:
            f.write(json.dumps([task.to_dict() for task in data])) if len(data) > 0 else f.write("")
        return True