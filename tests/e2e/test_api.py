import pytest
from uuid import uuid4

from src.database.sqlalchemy_repository import UserRepository
from src.domain.model import User


@pytest.fixture
def user(session):
    user = User(name="Test", email="test@exemplo.com", age=22)
    UserRepository(session).add(user)
    return user


def test_create_user(client):
    response = client.post("/usuarios", json={
        "nome": "Test",
        "email": "test@exemplo.com",
        "idade": 22
    })
    
    assert response.status_code == 201
    assert response.json()["nome"] == "Test"

def test_get_user(client, user):
    response = client.get(f"/usuarios/{user.id}")
    assert response.status_code == 200
    assert response.json()["nome"] == "Test"

def test_get_user_not_found(client):
    response = client.get(f"/usuarios/{uuid4()}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Usuário não encontrado."

def test_list_users(client, user):
    response = client.get("/usuarios")
    assert response.status_code == 200
    assert response.json() == [user.model_dump(mode="json", by_alias=True)]

def test_list_users_empty(client):
    response = client.get("/usuarios")
    assert response.status_code == 200
    assert response.json() == []

def test_update_user(client, user):
    response = client.put(f"/usuarios/{user.id}", json={
        "nome": "Test",
        "email": "test@exemplo.com",
        "idade": 26
    })
    assert response.status_code == 200
    assert response.json()["idade"] == 26

def test_update_user_not_found(client):
    response = client.put(f"/usuarios/{uuid4()}", json={
        "nome": "Test",
        "email": "test@exemplo.com",
        "idade": 26
    })
    assert response.status_code == 404
    assert response.json()["detail"] == "Usuário não encontrado."

def test_delete_user(client, user):
    response = client.delete(f"/usuarios/{user.id}")
    assert response.status_code == 200
    assert response.json() == None

def test_delete_user_not_found(client):
    response = client.delete(f"/usuarios/{uuid4()}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Usuário não encontrado."