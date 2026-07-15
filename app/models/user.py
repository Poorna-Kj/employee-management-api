from sqlmodel import SQLModel, Field
from typing import Optional


# class User(SQLModel, table=True):
#     __tablename__ = "users"

#     id: Optional[int] = Field(default=None, primary_key=True)
#     username: str = Field(unique=True)
#     password: str
#     role: str
class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)

    username: str = Field(unique=True, index=True)

    password: str

    role: str = "USER"

    is_active: bool = True