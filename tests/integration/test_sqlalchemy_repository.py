from src.domain.model import User
from src.database.sqlalchemy_repository import UserRepository


def test_repository_save_a_user(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    repo = UserRepository(session)
    repo.add(user)

    retrieved = repo.get(user.id)
    assert retrieved == user
    assert retrieved.name == "Test"


def test_repository_get_a_user(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    repo = UserRepository(session)
    repo.add(user)

    retrieved = repo.get(user.id)
    assert retrieved == user
    assert retrieved.name == "Test"


def test_repository_list_users(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    repo = UserRepository(session)
    repo.add(user)

    retrieved = repo.list()
    assert retrieved == [user]
    assert retrieved[0].name == "Test"


def test_repository_update_a_user(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    repo = UserRepository(session)
    repo.add(user)

    user.name = "Test2"
    repo.update(user)
    session.commit()

    retrieved = repo.get(user.id)
    assert retrieved == user
    assert retrieved.name == "Test2"


def test_repository_delete_a_user(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    repo = UserRepository(session)
    repo.add(user)

    repo.delete(user.id)
    session.commit()

    retrieved = repo.get(user.id)
    assert retrieved is None
