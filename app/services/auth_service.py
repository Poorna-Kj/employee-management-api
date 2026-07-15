from fastapi import HTTPException, status
from sqlmodel import Session

from app.core.security import (
    verify_password,
    create_access_token,
)

from app.repositories.user_repository import UserRepository


class AuthService:

    @staticmethod
    def login(session: Session, username: str, password: str):

        user = UserRepository.get_by_username(session, username)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )

        if not verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password"
            )

        if not user.is_active:
            raise HTTPException(
                status_code=403,
                detail="User is inactive"
            )

        token = create_access_token(
            {
                "sub": user.username,
                "role": user.role,
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer",
        }