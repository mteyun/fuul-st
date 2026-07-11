from sqlalchemy import String, Integer, ForeignKey, Column, Table, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

books_users = Table(
        "books_users",
        Base.metadata,
        Column("book_id", ForeignKey("books.id"), primary_key=True),
        Column("user_id", ForeignKey("users.id"), primary_key=True),
    )

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    title: Mapped[str] = mapped_column(String, nullable=False)

    author_id: Mapped[int] = mapped_column(Integer, ForeignKey('authors.id'), nullable=False)

    genre_id: Mapped[int] = mapped_column(Integer,ForeignKey('genres.id'),  nullable=False)

    date: Mapped[int] = mapped_column(Integer, nullable=False)

    created_at: Mapped[int] = mapped_column(Integer, nullable=False)

    updated_at: Mapped[int] = mapped_column(Integer, nullable=False)

    preview_url: Mapped[str] = mapped_column(String, nullable=False)

    author = relationship("Author", back_populates="books")

    genres = relationship("Genre", back_populates="books")

    is_read: Mapped[bool] = mapped_column(Boolean, nullable=False)


