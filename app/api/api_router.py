from fastapi import APIRouter

from api.authors.authors_router import router as authors_router
from api.books.books_router import router as books_router

api_router = APIRouter()

api_router.include_router(authors_router, prefix="/authors", tags=["Authors"])
api_router.include_router(books_router, prefix="/books", tags=["Books"])