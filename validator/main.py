from models import User
from utils import process_users

users:list[User] = [
    User(name="Alice", age=25),
    User(name="", age=30),
    User(name="Bob", age=-5),
    User(name="Charlie", age=200),
    User(name="Diana", age=28)
]

valid_users = process_users(users)

for user in valid_users:
    print(f"Valid user: {user.name}")