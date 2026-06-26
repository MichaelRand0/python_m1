from models import User
from utils import validate_user
from exceptions import ValidationError

def process_users(users: list[User]) -> list[User]:
    valid_users = []
    for user in users:
        try:
            validate_user(user)
            valid_users.append(user)
        except ValidationError as e:
            print(e)
    return valid_users