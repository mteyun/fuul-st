from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Genre(Base):
    __tablename__ = "genres"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    genres: Mapped[int] = mapped_column(Integer, nullable=False)

    books = relationship("Book", back_populates="genres")


