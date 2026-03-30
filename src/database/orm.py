from sqlalchemy import Table, Column, Integer, String, MetaData, Uuid
from sqlalchemy.orm import registry
from uuid import UUID, uuid4

mapper_registry = registry()
metadata = MetaData()

users_table = Table(
    "users",
    metadata,
    Column("id", Uuid(as_uuid=True), primary_key=True, default=uuid4),
    Column("name", String(50), nullable=False),
    Column("age", Integer, nullable=False),
    Column("email", String(255), unique=True, nullable=False),
)


class UserORM:
    def __init__(self, id: UUID, name: str, age: int, email: str):
        self.id = id
        self.name = name
        self.age = age
        self.email = email


_mappers_started = False


def start_mappers():
    """
    Start the mappers for the database.
    """
    global _mappers_started
    if _mappers_started:
        return
    mapper_registry.map_imperatively(UserORM, users_table)
    _mappers_started = True
