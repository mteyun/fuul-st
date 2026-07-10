from pydantic import BaseModel, ConfigDict, Field

class BookPicture(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    picture: str = Field(min_length=1, max_length=200)