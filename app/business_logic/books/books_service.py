from api.books.books_schemas import BookCreate
from data_access.books.books_repository import BooksRepository
from data_access.db.models.book import Book

class BooksService:
    def __init__(self, repo: BooksRepository):
        self.repo = repo
    async def get_books(self):
        return await self.repo.get_all()
    async def create_book(self, data: BookCreate):
        book = Book(
            title=data.title,
            published_year=data.published_year,
            author_id=data.author_id
        )
        return await self.repo.create(book)