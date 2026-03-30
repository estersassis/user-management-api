from src.core.repository import AbstractRepository
from src.domain.model import User
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from uuid import UUID

class UserService:
    def __init__(self, user_repository: AbstractRepository):
        self.user_repository = user_repository

    def create_user(self, user: User):
        if self.user_repository.get(user.id) is not None:
            raise UserAlreadyExistsError
        self.user_repository.add(user)
        return user

    def get_user(self, user_id: UUID):
        user = self.user_repository.get(user_id)
        if user is None:
            raise UserNotFoundError
        return user

    def list_users(self):
        return self.user_repository.list()

    def update_user(self, user: User):
        if self.user_repository.get(user.id) is None:
            raise UserNotFoundError
        self.user_repository.update(user)
        return user

    def delete_user(self, user_id: UUID):
        user = self.user_repository.get(user_id)
        if user is None:
            raise UserNotFoundError
        self.user_repository.delete(user_id)
        return user