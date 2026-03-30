from src.core.repository import AbstractRepository
from src.domain.model import User
from src.database.orm import UserORM
from uuid import UUID


class UserRepository(AbstractRepository):
    def __init__(self, session):
        self.session = session
    
    def to_orm(self, user: User) -> UserORM:
        return UserORM(
            id=user.id,
            name=user.name,
            email=user.email,
            age=user.age
        )
    
    def to_domain(self, user: UserORM) -> User:
        return User(
            id=user.id,
            name=user.name,
            email=user.email,
            age=user.age
        )

    def add(self, user: User):
        self.session.add(self.to_orm(user))
        self.session.commit()

    def get(self, reference: UUID) -> User | None:
        row = self.session.query(UserORM).filter_by(id=reference).first()
        if row is None:
            return None
        return self.to_domain(row)

    def list(self) -> list[User]:
        return [self.to_domain(user) for user in self.session.query(UserORM).all()]

    def update(self, user: User):
        self.session.merge(self.to_orm(user))
        self.session.commit()
    
    def delete(self, reference: UUID):
        row = self.session.query(UserORM).filter_by(id=reference).first()
        if row is not None:
            self.session.delete(row)
        self.session.commit()