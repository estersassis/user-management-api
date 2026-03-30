from src.domain.model import User
from src.domain.service import UserService
from tests.unit.faker_repository import FakerUserRepository
from tests.unit.faker_cache import SpyUserCache


def test_get_user_uses_cache_when_available():
    repo = FakerUserRepository()
    cache = SpyUserCache()
    service = UserService(repo, cache)

    user = User(name="Ester", email="ester@exemplo.com", age=22)
    cache.set_user(user)

    result = service.get_user(user.id)

    assert result.id == user.id
    assert repo.get(user.id) is None


def test_list_users_uses_cache_when_available():
    repo = FakerUserRepository()
    cache = SpyUserCache()
    service = UserService(repo, cache)

    cached_user = User(name="Ester", email="ester@exemplo.com", age=22)
    cache.set_users([cached_user])

    result = service.list_users()

    assert len(result) == 1
    assert result[0].id == cached_user.id


def test_create_update_delete_invalidate_cache():
    repo = FakerUserRepository()
    cache = SpyUserCache()
    service = UserService(repo, cache)

    user = User(name="Ester", email="ester@exemplo.com", age=22)
    service.create_user(user)
    user.age = 23
    service.update_user(user)
    service.delete_user(user.id)

    assert cache.invalidated_users_calls == 3
    assert cache.invalidated_user_ids == [user.id, user.id, user.id]
