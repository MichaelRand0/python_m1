from models import Status

class Task:
    def __init__(self, name: str):
        self.name = name
        self.status:Status = Status.ACTIVE
        self.id:int = 0
    
    def complete(self):
        self.status = Status.DONE
    
    def activate(self):
        self.status = Status.ACTIVE