from models import Task
from services import StorageService
from exceptions import EmptyNameError
from typing import Optional
from models import Choice, Status

class TaskService:
    def __init__(self):
        self.storage = StorageService()
        self.tasks: list[Task] = self._load()

    def _load(self) -> list[Task]:
        return self.storage.load()
    
    def add(self, name: str) -> Task:
        if len(name.strip()) > 0:
            newTask = Task(name, self.next_id(), Status.ACTIVE)
            self.tasks.append(newTask)
            self.storage.save(self.tasks)
            return newTask
        else:
            raise EmptyNameError
    
    def next_id(self):
        return max((task.id for task in self.tasks), default=0) + 1
        
    def get_choices(self) -> list[Choice]:
        result = []
        for choice in Choice:
            if len(self.active_tasks) < 1 and choice == Choice.DONE:
                pass
            elif len(self.tasks) < 1 and choice == Choice.DELETE:
                pass
            else:
                result.append(choice.value)
        return result
    
    @staticmethod
    def print_tasks(tasks: list[Task]):
        for i, task in enumerate(tasks):
            print(f"[{i + 1}] {"✓" if task.status == Status.DONE else "○"} {task.name}")

    def find_task_by_name(self, name: str) -> Optional[Task]:
        return next((task for task in self.tasks if task.name == name), None)
    
    def delete(self, id: int) -> list[Task]:
        updated = [task for task in self.tasks if not task.id == id]
        self.tasks = updated
        self.storage.save(self.tasks)
        return updated
    
    def done(self, id: int) -> list[Task]:
        updated = [Task(task.name, task.id, Status.DONE if task.id == id else task.status) for task in self.tasks]
        self.tasks = updated
        self.storage.save(self.tasks)
        return updated
    
    @property
    def active_tasks(self) -> list[Task]:
        return [task for task in self.tasks if task.status == Status.ACTIVE]
    
    @property
    def done_tasks(self) -> list[Task]:
        return [task for task in self.tasks if task.status == Status.DONE]