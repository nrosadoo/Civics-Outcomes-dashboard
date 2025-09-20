import os
from sqlalchemy import create_engine
def get_db_url() -> str:
    return os.getenv("DATABASE_URL", "sqlite:///./civics.sqlite")
def get_engine():
    return create_engine(get_db_url(), future=True)
