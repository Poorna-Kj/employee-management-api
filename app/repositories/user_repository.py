from typing import Optional

from sqlmodel import Session, select

from app.models.user import User


class UserRepository:

    @staticmethod
    def get_by_username(session: Session, username: str) -> Optional[User]:
        statement = select(User).where(User.username == username)
        return session.exec(statement).first()