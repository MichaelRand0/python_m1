class AppError(Exception):
    pass

class EmptyNameError(AppError):
    def __init__(self):
        super().__init__("Name cannot be empty")

class TaskNotFoundError(AppError):
    def __init__(self):
        super().__init__("Task not found")