from models import User
from exceptions import InvalidAgeError, EmptyFieldError

def validate_user(user: User) -> User:
    for key, value in vars(user).items():
        if value == "":
            raise EmptyFieldError(key)
    if user.age < 0 or user.age > 120:
        raise InvalidAgeError(user.age)
    
    return user