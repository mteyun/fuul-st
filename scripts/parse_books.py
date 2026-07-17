import json
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


PAGE_URL = (
    "https://books.toscrape.com/"
    "catalogue/category/books_1/page-2.html"
)

OUTPUT_FILE = Path("data/books.json")

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def get_page_html(url: str) -> str:
    response = requests.get(
        url,
        timeout=10,
        headers={
            "User-Agent": "Mozilla/5.0",
        },
    )

    response.raise_for_status()

    return response.text


def parse_books(html: str) -> dict[str, dict]:
    soup = BeautifulSoup(html, "html.parser")

    books = {}

    book_cards = soup.select("article.product_pod")

    for card in book_cards:
        link_element = card.select_one("h3 a")
        price_element = card.select_one("p.price_color")
        rating_element = card.select_one("p.star-rating")
        availability_element = card.select_one(
            "p.instock.availability"
        )
        image_element = card.select_one("img.thumbnail")

        relative_book_url = link_element["href"]
        relative_image_url = image_element["src"]

        book_url = urljoin(PAGE_URL, relative_book_url)
        image_url = urljoin(PAGE_URL, relative_image_url)

        book_key = relative_book_url.split("/")[-2]

        rating_name = rating_element.get("class", [])[-1]

        price_text = price_element.get_text(strip=True)
        price_clean = re.sub(r'[^\d.]', '', price_text)  # удаляет всё, кроме цифр и точки
        price = float(price_clean)

        availability_text = availability_element.get_text(
            strip=True
        )

        books[book_key] = {
            "title": link_element["title"],
            "price": price,
            "rating": RATING_MAP.get(rating_name),
            "is_available": availability_text == "In stock",
            "source_url": book_url,
            "image_url": image_url,
        }

    return books


def save_to_json(
    data: dict[str, dict],
    file_path: Path,
) -> None:
    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with file_path.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4,
        )


def main() -> None:
    html = get_page_html(PAGE_URL)
    books = parse_books(html)
    save_to_json(books, OUTPUT_FILE)

    print(f"Получено книг: {len(books)}")
    print(f"Данные сохранены в {OUTPUT_FILE}")


if __name__ == "__main__":
    main()