import pytest
from uuid import uuid4
from src.domain.model import User
from src.domain.service import UserService
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from tests.unit.faker_repository import FakerUserRepository

def test_service_create_user_success():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    service.create_user(user_in)
    
    assert user_in in repo.users
    assert len(repo.users) == 1

def test_service_create_user_already_exists():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    service.create_user(user_in)
    
    with pytest.raises(UserAlreadyExistsError):
        service.create_user(user_in)

def test_service_get_user_success():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    repo.users.append(user_in)
    
    assert service.get_user(user_in.id) is not None
    assert service.get_user(user_in.id).name == "Test"

def test_service_get_user_not_found():
    repo = FakerUserRepository()
    service = UserService(repo)

    with pytest.raises(UserNotFoundError):
        service.get_user(uuid4())

def test_service_list_users_success():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    service.create_user(user_in)
    
    assert service.list_users() is not None
    assert service.list_users()[0].name == "Test"

def test_service_list_users_empty():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    assert service.list_users() is not None
    assert len(service.list_users()) == 0

def test_service_update_user_success():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    service.create_user(user_in)
    
    user_in.name = "Test2"
    service.update_user(user_in)
    
    assert repo.get(user_in.id) is not None
    assert repo.get(user_in.id).name == "Test2"

def test_service_update_user_not_found():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    with pytest.raises(UserNotFoundError):
        service.update_user(User(name="Test", email="test@exemplo.com", age=22))

def test_service_delete_user_success():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    user_in = User(name="Test", email="test@exemplo.com", age=22)
    service.create_user(user_in)
    
    assert service.delete_user(user_in.id) is not None
    assert repo.get(user_in.id) is None

def test_service_delete_user_not_found():
    repo = FakerUserRepository()
    service = UserService(repo)
    
    with pytest.raises(UserNotFoundError):
        service.delete_user(uuid4())