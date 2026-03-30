from uuid import UUID
from src.core.cache import AbstractUserCache
from src.domain.model import User


class SpyUserCache(AbstractUserCache):
    def __init__(self):
        self.user_cache: dict[UUID, User] = {}
        self.users_cache: list[User] | None = None
        self.invalidated_user_ids: list[UUID] = []
        self.invalidated_users_calls = 0

    def get_user(self, user_id: UUID) -> User | None:
        return self.user_cache.get(user_id)

    def set_user(self, user: User) -> None:
        self.user_cache[user.id] = user

    def get_users(self) -> list[User] | None:
        return self.users_cache

    def set_users(self, users: list[User]) -> None:
        self.users_cache = list(users)

    def invalidate_user(self, user_id: UUID) -> None:
        self.invalidated_user_ids.append(user_id)
        self.user_cache.pop(user_id, None)

    def invalidate_users(self) -> None:
        self.invalidated_users_calls += 1
        self.users_cache = None
