from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.authors.authors_schemas import AuthorCreate, AuthorRead
from business_logic.authors.authors_service import AuthorsService
from data_access.authors.authors_repository import AuthorsRepository
from data_access.db.session import get_db

router = APIRouter()


def get_authors_service(db: AsyncSession = Depends(get_db)) -> AuthorsService:
    repo = AuthorsRepository(db)
    return AuthorsService(repo)


@router.get("/", response_model=list[AuthorRead])
async def get_authors(
    service: AuthorsService = Depends(get_authors_service),
):
    return await service.get_authors()


@router.post("/", response_model=AuthorRead)
async def create_author(
    author: AuthorCreate,
    service: AuthorsService = Depends(get_authors_service),
):
    return await service.create_author(author)