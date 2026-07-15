import asyncio
import logging
from urllib.parse import urljoin

from .cleaner import clean_description, clean_title
from .client import PoliteClient
from .config import settings
from .exporter import save_books
from .models import BookProduct
from .parser import (
    has_next_page,
    parse_category_links,
    parse_detail,
    parse_listing,
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")
logger = logging.getLogger(__name__)

INDEX_URL = settings.base_url + "/catalogue/category/books_1/index.html"


async def scrape() -> list[BookProduct]:
    client = PoliteClient()
    books: list[BookProduct] = []

    try:
        logger.info("Fetching category index from %s", INDEX_URL)
        index_html = await client.fetch(INDEX_URL)
        if index_html is None:
            logger.error("robots.txt disallows the category index")
            return books

        categories = parse_category_links(index_html, INDEX_URL)
        logger.info("Found %d categories", len(categories))

        pages_fetched = 0
        for cat_name, cat_url in categories:
            if pages_fetched >= settings.max_pages:
                logger.info("Reached max page limit (%d)", settings.max_pages)
                break

            cat_html = await client.fetch(cat_url)
            if cat_html is None:
                logger.warning("Skipping %s (disallowed by robots.txt)", cat_url)
                continue
            pages_fetched += 1
            cur_cat_url: str | None = cat_url

            while cur_cat_url:
                listings = parse_listing(cat_html)
                logger.info("  %s: %d books on page", cat_name, len(listings))

                for listing in listings:
                    detail_url = urljoin(cur_cat_url, listing["relative_url"])
                    detail_html = await client.fetch(detail_url)
                    if detail_html is None:
                        continue
                    pages_fetched += 1

                    book = parse_detail(detail_html, listing, cat_name, detail_url)
                    book.title = clean_title(book.title)
                    book.description = clean_description(book.description)
                    books.append(book)

                    if pages_fetched >= settings.max_pages:
                        break

                if pages_fetched >= settings.max_pages:
                    break

                next_url = has_next_page(cat_html, cur_cat_url)
                if next_url:
                    cat_html = await client.fetch(next_url)
                    if cat_html:
                        cur_cat_url = next_url
                        pages_fetched += 1
                    else:
                        cur_cat_url = None
                else:
                    cur_cat_url = None

    finally:
        await client.close()

    return books
