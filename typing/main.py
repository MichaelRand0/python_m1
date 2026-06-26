from typing import Optional, TypeVar, Literal
from abc import ABC, abstractmethod
from pathlib import Path
import json

class Storable(ABC):
    @abstractmethod
    def save(self, data: dict) -> bool: ...
    @abstractmethod
    def load(self, id: int) -> Optional[dict]: ...
    @abstractmethod
    def delete(self, id: int) -> bool: ...

class InMemoryStorage(Storable):
    
    def __init__(self):
        self.memoryData: list[dict] = []
    def save(self, data) -> bool:
        self.memoryData.append(data)
    def load(self, id) -> dict:
        return next((item for item in self.memoryData if item["id"] == id), None)
    def delete(self, id) -> bool:
        self.memoryData = list((item for item in self.memoryData if item["id"] != id))

class FileStorage(Storable):
    file = Path("typing/storage.json")
    def save(self, data):
        prev: list[dict] = []
        with self.file.open("r") as f:
            content = f.read()
            prev = json.loads(content) if content else []
        with self.file.open("w") as fa:
                prev.append(data)
                fa.write(json.dumps(prev))
        return True
    def load(self, id):
        with self.file.open("r") as f:
            content = f.read()
            items = json.loads(content) if content else []
            return next((item for item in items if item["id"] == id), None)
    def delete(self, id: int):
        filtered:list[dict] = []
        with self.file.open("r") as f:
            content = f.read()
            data = list(json.loads(content)) if content else []
            filtered = list((item for item in data if item["id"] != id))
        with self.file.open("w") as fw:
            fw.write(json.dumps(filtered))
        return True

S = TypeVar("S", bound=Storable)

operations_type = Literal["save", "delete", "load"]

storage = FileStorage()

memoryStorage = InMemoryStorage()

def batch_save(storage: S, items: list[dict]) -> list[bool]:
    return [storage.save(item) for item in items]

def log_operation(operation: operations_type, key: str):
    print(f"[OPERATION] {operation} {key}")

batch_save(storage, [{"name": "Alice", "id": 0, "age": "18"}, {"name": "John", "id": 1, "age": "32"}])

log_operation("save", "name")