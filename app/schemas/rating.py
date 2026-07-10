from pydantic import BaseModel, ConfigDict, Field

class BookRating(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    value: str = Field(min_length=1, max_length=200)