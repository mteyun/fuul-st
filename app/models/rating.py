from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Rating(Base):
    __tablename__ = "ratings"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    rating: Mapped[int] = mapped_column(Integer, nullable=False)

    value: Mapped[int] = mapped_column(Integer, nullable=False)


    books = relationship("Book", back_populates="ratings")





