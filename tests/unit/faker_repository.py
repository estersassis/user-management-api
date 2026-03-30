from src.core.repository import AbstractRepository
from src.domain.model import User
from uuid import UUID


class FakerUserRepository(AbstractRepository):
    def __init__(self, users=None):
        self.users = list(users or [])

    def add(self, user: User):
        self.users.append(user)

    def get(self, user_id: UUID):
        return next((u for u in self.users if u.id == user_id), None)

    def list(self):
        return list(self.users)

    def update(self, user: User):
        old = self.get(user.id)
        if old is not None:
            self.users.remove(old)
        self.users.append(user)

    def delete(self, user_id: UUID):
        u = self.get(user_id)
        if u is not None:
            self.users.remove(u)
