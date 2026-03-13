from pydantic import BaseModel
class AuthorCreate(BaseModel):
    first_name: str
    last_name: str
    birth_year: int
class AuthorRead(BaseModel):
    id: int
    first_name: str
    last_name: str
    birth_year: int
    model_config = {"from_attributes": True}