import os

from typing import Literal
from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

load_dotenv()

def get_database_url(*, driver: Literal['psycopg2']
                     | Literal['asyncpg']):
    postgres_user = os.getenv('POSTGRES_USER')
    postgres_password = os.getenv('POSTGRES_PASSWORD')
    postgres_db = os.getenv('POSTGRES_DB')
    postgres_host = os.getenv('POSTGRES_HOST')
    postgres_port = os.getenv('POSTGRES_PORT')

    postgresql_connection_string = f'postgresql+{driver}://{postgres_user}:{postgres_password}@{postgres_host}:{postgres_port}/{postgres_db}'

    return postgresql_connection_string

postgresql_connection_string = get_database_url(
    driver='asyncpg'
)

engine = create_async_engine(
    postgresql_connection_string
)

SessionLocal = async_sessionmaker(
    bind = engine,
    autoflush=False
)

class Base(DeclarativeBase):
    pass

async def get_session_async():
    async with SessionLocal() as session:
        yield session