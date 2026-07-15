# from sqlmodel import create_engine


# engine = create_engine(DATABASE_URL, echo=True)

from sqlmodel import SQLModel, Session, create_engine
# from app.core.config import settings

DATABASE_URL = "postgresql://postgres:Poorna1712@localhost:5432/employee_db"

# engine = create_engine(
#     settings.DATABASE_URL,
#     echo=True
# )
engine = create_engine(
    DATABASE_URL,
    echo=True
)

def get_session():
    with Session(engine) as session:
        yield session