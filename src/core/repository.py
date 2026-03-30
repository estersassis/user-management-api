import abc
from uuid import UUID

from src.domain.model import User


class AbstractRepository(abc.ABC):
    @abc.abstractmethod
    def add(self, user: User):
        raise NotImplementedError

    @abc.abstractmethod
    def get(self, reference: UUID) -> User | None:
        raise NotImplementedError
    
    @abc.abstractmethod
    def list(self) -> list[User]:
        raise NotImplementedError
    
    @abc.abstractmethod
    def update(self, user: User):
        raise NotImplementedError
    
    @abc.abstractmethod
    def delete(self, reference: UUID):
        raise NotImplementedError