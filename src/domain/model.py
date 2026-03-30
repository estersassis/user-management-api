import re
from uuid import UUID, uuid4
from pydantic import BaseModel, ConfigDict, Field, field_validator


class User(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: UUID = Field(default_factory=uuid4)
    name: str = Field(validation_alias="nome", serialization_alias="nome")
    email: str = Field(validation_alias="email", serialization_alias="email")
    age: int = Field(validation_alias="idade", serialization_alias="idade")

    @field_validator("email")
    def validate_email(cls, v):
        if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", v):
            raise ValueError("Email inválido")
        return v
    