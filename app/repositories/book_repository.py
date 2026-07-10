from sqlalchemy.orm import Session

from app.models.book import Book


class BookRepository:


     def delete(self, book: Book) -> None:
        self.db.delete(book)
        self.db.commit()


     def get_by_id(
            self,
            book_id: int,
    ) -> type[Book] | None:
        return (
            self.db.query(Book)
            .filter(describe_book.id == book_id)
            .first()
        )


     def get_all(self) -> list[type[Book]]:
        return self.db.query(Book).all()


     def _upsert(self, book: Book) -> Book:
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)

        return book

     def update(self, book: Book) -> Book:
        return self._upsert(book)



     def create(self, book: Book) -> Book:
        return self._upsert(book)



     def __init__(self, db: Session):
        self.db = db