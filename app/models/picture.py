from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Pictures(Base):
    __tablename__ = "picture"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    picture: Mapped[str] = mapped_column(String, nullable=False)

    books = relationship("Picture", back_populates="book")