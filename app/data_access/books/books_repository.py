from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data_access.db.models.book import Book


class BooksRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Book]:
        result = await self.db.execute(select(Book))
        return result.scalars().all()

    async def create(self, book: Book) -> Book:
        self.db.add(book)
        await self.db.commit()
        await self.db.refresh(book)
        return book