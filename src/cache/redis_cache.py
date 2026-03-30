from uuid import UUID
import json
from redis import Redis
from redis.exceptions import RedisError
from src.core.cache import AbstractUserCache
from src.domain.model import User


class RedisUserCache(AbstractUserCache):
    USER_KEY_PREFIX = "users:get:"
    USERS_KEY = "users:list"
    TTL_SECONDS = 300

    def __init__(self, redis_client: Redis):
        self.redis_client = redis_client

    def _user_key(self, user_id: UUID) -> str:
        return f"{self.USER_KEY_PREFIX}{user_id}"

    def get_user(self, user_id: UUID) -> User | None:
        """
        Get a user by ID and set the cache.
        """
        try:
            cached_user = self.redis_client.get(self._user_key(user_id))
            if cached_user is None:
                return None
            return User.model_validate_json(cached_user)
        except (RedisError, ValueError):
            return None

    def set_user(self, user: User) -> None:
        """
        Set a user by ID and set the cache.
        """
        try:
            self.redis_client.setex(
                self._user_key(user.id), self.TTL_SECONDS, user.model_dump_json()
            )
        except RedisError:
            return None

    def get_users(self) -> list[User] | None:
        """
        Get all users and set the cache.
        """
        try:
            cached_users = self.redis_client.get(self.USERS_KEY)
            if cached_users is None:
                return None

            payload = json.loads(cached_users)
            return [User.model_validate(item) for item in payload]
        except (RedisError, json.JSONDecodeError, ValueError):
            return None

    def set_users(self, users: list[User]) -> None:
        """
        Set all users and set the cache.
        """
        try:
            users_payload = [user.model_dump(mode="json") for user in users]
            self.redis_client.setex(
                self.USERS_KEY, self.TTL_SECONDS, json.dumps(users_payload)
            )
        except RedisError:
            return None

    def invalidate_user(self, user_id: UUID) -> None:
        """
        Invalidate a user by ID and set the cache.
        """
        try:
            self.redis_client.delete(self._user_key(user_id))
        except RedisError:
            return None

    def invalidate_users(self) -> None:
        """
        Invalidate all users and set the cache.
        """
        try:
            self.redis_client.delete(self.USERS_KEY)
        except RedisError:
            return None
