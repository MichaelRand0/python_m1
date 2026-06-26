from typing import TypedDict
from models import Task
from dataclasses import dataclass

@dataclass
class TaskListElapsed(TypedDict):
    tasks: list[TaskElapsed] | None
    elapsed: float

@dataclass
class TaskElapsed(TypedDict):
    task: Task | None
    elapsed: float