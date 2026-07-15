# from pydantic_settings import BaseSettings


# class Settings(BaseSettings):
#     DATABASE_URL: str = "postgresql://postgres:Poorna1712@localhost:5432/employee_db"

#     SECRET_KEY: str = "your-super-secret-key-change-this"
#     ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

#     class Config:
#         env_file = ".env"
#         case_sensitive = True


# settings = Settings()

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()