import asyncio

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from src.app.log import setup_logger
from src.app.secrets import DB_PATH

logger = setup_logger(__name__)
class Base(DeclarativeBase):
    pass


# work with db class
class Database:
    def __init__(self, db_url: str = f"sqlite+aiosqlite:///{DB_PATH}"):
        self.engine = create_async_engine(
            db_url,
            echo=True,
            future=True,
        )
        self.async_session_maker = async_sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )

    # base methods
    async def create_tables(self):
        """Создание всех таблиц"""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def drop_tables(self):
        """Удаление всех таблиц (для тестов)"""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
    # use like fastapi dependency
    async def get_session(self):
        try:
            async with self.async_session_maker() as session:
                yield session
                await session.commit()
        except SQLAlchemyError as e:
            logger.error(f"Get error with db process: {e}")
            raise e


database = Database()


if __name__ == "__main__":
    asyncio.run(database.drop_tables())
    asyncio.run(database.create_tables())
