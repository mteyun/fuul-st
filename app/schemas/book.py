from pydantic import BaseModel, ConfigDict, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    rating: int = Field(min_length=1, max_length=200)
    genre_id: int = Field(min_length=1, max_length=200)
    is_read: bool = Field(min_length=200, max_length=200)
    author_id: int = Field(min_length=1, max_length=200)
    date: int = Field(min_length=1, max_length=200)
    preview_url: int = Field(min_length=1, max_length=200)
    date: int = Field(min_length=1, max_length=200)



class BookUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    author: str | None = Field(default=None, min_length=1, max_length=200)


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    author: str

class describe_book(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    rating: int = Field(min_length=1, max_length=200)
    create_at: int = Field(min_length=1, max_length=200)
    update_at: int = Field(min_length=1, max_length=200)
    picture_id: int = Field(min_length=1, max_length=200)
    date: int = Field(min_length=1, max_length=200)








