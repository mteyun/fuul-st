from pydantic import BaseModel, ConfigDict, Field

class BookGenre(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    genre: str = Field(min_length=1, max_length=200)