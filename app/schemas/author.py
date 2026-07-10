from pydantic import BaseModel, ConfigDict, Field

class BookAuthor(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    birth_year: str = Field(min_length=1, max_length=200)