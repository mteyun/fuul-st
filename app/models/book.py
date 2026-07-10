from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    title: Mapped[str] = mapped_column(String, nullable=False)

    author_id: Mapped[int] = mapped_column(Integer, nullable=False)

    rating: Mapped[int] = mapped_column(Integer, nullable=False)

    date: Mapped[int] = mapped_column(Integer, nullable=False)

    create_at: Mapped[int] = mapped_column(Integer, nullable=False)

    update_at: Mapped[int] = mapped_column(Integer, nullable=False)

    picture_id: Mapped[int] = mapped_column(Integer, nullable=False)

    authors = relationship("Author", back_populates="books")

    genres = relationship("Book", back_populates="genres")

    pictures = relationship("Book", back_populates="pictures")

    ratings = relationship("Book", back_populates="ratings")

    users = relationship("Book", back_populates="books")


