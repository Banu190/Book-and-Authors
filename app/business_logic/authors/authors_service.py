from api.authors.authors_schemas import AuthorCreate
from data_access.authors.authors_repository import AuthorsRepository
from data_access.db.models.author import Author
class AuthorsService:
    def __init__(self, repo: AuthorsRepository):
        self.repo = repo
    async def get_authors(self):
        return await self.repo.get_all()
    async def create_author(self, data: AuthorCreate):
        author = Author(
            first_name=data.first_name,
            last_name=data.last_name,
            birth_year=data.birth_year
        )
        return await self.repo.create(author)