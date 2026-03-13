from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data_access.db.models.author import Author


class AuthorsRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Author]:
        result = await self.db.execute(select(Author))
        return result.scalars().all()

    async def create(self, author: Author) -> Author:
        self.db.add(author)
        await self.db.commit()
        await self.db.refresh(author)
        return author