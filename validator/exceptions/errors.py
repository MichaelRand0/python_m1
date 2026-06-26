
class AppError(Exception):
    pass

class ValidationError(AppError):
    pass

class EmptyFieldError(ValidationError):
    def __init__(self, field: str):
        super().__init__(f"{field} cannot be empty")

class InvalidAgeError(ValidationError):
    def __init__(self, age: int):
        super().__init__(f"Invalid age: {age}")

