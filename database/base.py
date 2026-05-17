from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from typing import AsyncGenerator
from configs.config import DB_USER, DB_PASSWORD, DB_HOST, DB_NAME, DB_PORT

DATABASE_URL = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"  # PostgreSQL URL for async connections

# Create async engine
engine = create_async_engine(DATABASE_URL)

# Async session factory
AsyncSessionLocal = async_sessionmaker(
    autoflush=False,
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Description: get_db will make the session open and close once the API call is completed
    """
    async with AsyncSessionLocal() as db:
        try:
            yield db
        finally:
            await db.close()