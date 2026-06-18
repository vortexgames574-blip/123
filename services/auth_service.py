import bcrypt
from repository.user_repository import UserRepository

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

class AuthService:
    def __init__(self, user_repo=None):
        self.user_repo = user_repo or UserRepository()

    def register(self, username: str, password: str, role="USER"):
        if self.user_repo.get_by_username(username):
            return False
        hashed = hash_password(password)
        self.user_repo.create(username, hashed, role)
        return True

    def login(self, username: str, password: str):
        user = self.user_repo.get_by_username(username)
        if user and verify_password(password, user.password):
            return user
        return None