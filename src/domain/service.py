from src.core.repository import AbstractRepository
from src.core.cache import AbstractUserCache, NoOpUserCache
from src.domain.model import User
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from uuid import UUID


class UserService:
    def __init__(
        self,
        user_repository: AbstractRepository,
        user_cache: AbstractUserCache | None = None,
    ):
        self.user_repository = user_repository
        self.user_cache = user_cache or NoOpUserCache()

    def create_user(self, user: User):
        """
        Create a new user and invalidate the cache.
        """
        if self.user_repository.get(user.id) is not None:
            raise UserAlreadyExistsError
        self.user_repository.add(user)
        self.user_cache.invalidate_users()
        self.user_cache.invalidate_user(user.id)
        return user

    def get_user(self, user_id: UUID):
        """
        Get a user by ID and set the cache.
        """
        cached_user = self.user_cache.get_user(user_id)
        if cached_user is not None:
            return cached_user

        user = self.user_repository.get(user_id)
        if user is None:
            raise UserNotFoundError
        self.user_cache.set_user(user)
        return user

    def list_users(self):
        """
        List all users and set the cache.
        """
        cached_users = self.user_cache.get_users()
        if cached_users is not None:
            return cached_users

        users = self.user_repository.list()
        self.user_cache.set_users(users)
        return users

    def update_user(self, user: User):
        """
        Update a user and invalidate the cache.
        """
        if self.user_repository.get(user.id) is None:
            raise UserNotFoundError
        self.user_repository.update(user)
        self.user_cache.invalidate_users()
        self.user_cache.invalidate_user(user.id)
        return user

    def delete_user(self, user_id: UUID):
        """
        Delete a user and invalidate the cache.
        """
        user = self.user_repository.get(user_id)
        if user is None:
            raise UserNotFoundError
        self.user_repository.delete(user_id)
        self.user_cache.invalidate_users()
        self.user_cache.invalidate_user(user_id)
        return user
