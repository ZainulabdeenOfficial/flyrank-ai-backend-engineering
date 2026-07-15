import asyncio
import sys

from .exporter import save_books
from .main import scrape


def main() -> None:
    books = asyncio.run(scrape())
    if not books:
        print("No books scraped.")
        sys.exit(1)
    path = save_books(books)
    print(f"Saved {len(books)} books to {path}")


if __name__ == "__main__":
    main()
