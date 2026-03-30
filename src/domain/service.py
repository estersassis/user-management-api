from src.core.repository import AbstractRepository
from src.domain.model import User
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from uuid import UUID

class UserService:
    def __init__(self, user_repository: AbstractRepository):
        self.user_repository = user_repository

    def create_user(self, user: User):
        ...

    def get_user(self, user_id: UUID):
        ...

    def list_users(self):
        ...

    def update_user(self, user: User):
        ...

    def delete_user(self, user_id: UUID):
        ...