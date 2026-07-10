from pydantic import BaseModel, ConfigDict, Field

class BookProfile(BaseModel):
    id: int = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=200)
    readbook_id: str = Field(min_length=1, max_length=200)