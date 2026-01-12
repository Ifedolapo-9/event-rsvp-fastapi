from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from app.core.config import settings

load_dotenv()

engine = create_engine(
    settings.DATABASE_URL,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# import os
# from dotenv import load_dotenv
# from app.core.config import settings

# load_dotenv()
# SQL_ALCHEMY_DATABASE_URL = " "

# engine = create_engine(
#     settings.DATABASE_URL,
# )

# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)