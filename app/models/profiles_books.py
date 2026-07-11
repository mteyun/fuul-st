from sqlalchemy import Column, Integer, ForeignKey

from database import Base


class Profile_Book(Base):
    __tablename__ = 'profile_book'
    id = Column(Integer, primary_key=True)
    profile_id =  Column(Integer(), ForeignKey("profiles.id"))
    book_id =  Column(Integer(), ForeignKey("books.id"))

    # author - profile
    # book - book