from uuid import UUID
from src.domain.model import User


class AbstractUserCache:
    def get_user(self, user_id: UUID) -> User | None:
        raise NotImplementedError

    def set_user(self, user: User) -> None:
        raise NotImplementedError

    def get_users(self) -> list[User] | None:
        raise NotImplementedError

    def set_users(self, users: list[User]) -> None:
        raise NotImplementedError

    def invalidate_user(self, user_id: UUID) -> None:
        raise NotImplementedError

    def invalidate_users(self) -> None:
        raise NotImplementedError


class NoOpUserCache(AbstractUserCache):
    def get_user(self, user_id: UUID) -> User | None:
        return None

    def set_user(self, user: User) -> None:
        return None

    def get_users(self) -> list[User] | None:
        return None

    def set_users(self, users: list[User]) -> None:
        return None

    def invalidate_user(self, user_id: UUID) -> None:
        return None

    def invalidate_users(self) -> None:
        return None
