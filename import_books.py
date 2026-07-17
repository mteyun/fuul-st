# асинхронность не используется
import json
from pathlib import Path

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.book_repository import BookRepository
from app.schemas.book import BookCreate
from app.services.book_service import BookService


def get_book_service(
    db: Session = Depends(get_db),
) -> BookService:
    return BookService(db)


JSON_FILE = Path("data/books.json")


def read_json(file_path: Path) -> dict[str, dict]:
    with file_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        return json.load(file)


def import_books(
    service: BookService = Depends(get_book_service),
) -> None:
    books_data = read_json(JSON_FILE)

    created_count = 0
    error_count = 0

    for external_id, book_data in books_data.items():
        try:
            book_create = BookCreate(
                external_id=external_id,
                title=book_data["title"],
                price=book_data["price"],
                rating=book_data["rating"],
                source_url=book_data["source_url"],
                preview_url=book_data["image_url"],
                author='Неизвестный автор',
                genre_id=book_data["genre_id"]
            )

            author: str = Field(min_length=1, max_length=200)


            is_read: bool = Field(min_length=200, max_length=200)
            date: int = Field(min_length=1, max_length=200)
            preview_url: int = Field(min_length=1, max_length=200)
            date: int = Field(min_length=1, max_length=200)


            service.create(book_create)

            created_count += 1

        except Exception as error:
            error_count += 1

            print(
                f"Не удалось импортировать "
                f"{external_id}: {error}"
            )

    print(f"Добавлено записей: {created_count}")
    print(f"Ошибок: {error_count}")


if __name__ == "__main__":
    import_books()