from pydantic import BaseModel
class BookCreate(BaseModel):
    title: str
    published_year: int
    author_id: int
class BookRead(BaseModel):
    id: int
    title: str
    published_year: int
    author_id: int
    model_config = {"from_attributes": True}