from sqlalchemy import Table, Column, Integer, ForeignKey, Boolean

from app.database import Base


users_books = Table('users_books', Base.metadata,
    Column('user_id', Integer(), ForeignKey("users.id")),
    Column('book_id', Integer(), ForeignKey("books.id")),
    Column('rating', Integer()),
    Column('is_read', Boolean()),
)
