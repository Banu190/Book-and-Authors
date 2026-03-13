from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.books.books_schemas import BookCreate, BookRead
from business_logic.books.books_service import BooksService
from data_access.books.books_repository import BooksRepository
from data_access.db.session import get_db

router = APIRouter()


def get_books_service(db: AsyncSession = Depends(get_db)) -> BooksService:
    repo = BooksRepository(db)
    return BooksService(repo)


@router.get("/", response_model=list[BookRead])
async def get_books(
    service: BooksService = Depends(get_books_service),
):
    return await service.get_books()


@router.post("/", response_model=BookRead)
async def create_book(
    book: BookCreate,
    service: BooksService = Depends(get_books_service),
):
    return await service.create_book(book)