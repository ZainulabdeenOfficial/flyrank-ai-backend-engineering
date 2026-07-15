import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from .models import BookProduct


def _parse_rating(cls: str) -> int:
    mapping = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    for name, val in mapping.items():
        if name in cls:
            return val
    return 0


def _parse_price(text: str) -> float:
    cleaned = re.sub(r"[^\d.]", "", text)
    return float(cleaned) if cleaned else 0.0


def _parse_availability(text: str) -> bool:
    return "In stock" in text


def parse_listing(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "lxml")
    books: list[dict] = []
    for article in soup.select("article.product_pod"):
        title_el = article.select_one("h3 a")
        price_el = article.select_one("p.price_color")
        rating_el = article.select_one("p.star-rating")
        relative = title_el.get("href", "") if title_el else ""
        books.append({
            "title": title_el.get("title", "") if title_el else "",
            "price_raw": price_el.get_text(strip=True) if price_el else "",
            "rating_cls": rating_el.get("class", []) if rating_el else [],
            "relative_url": relative,
        })
    return books


def parse_detail(html: str, listing: dict, category: str, product_url: str) -> BookProduct:
    soup = BeautifulSoup(html, "lxml")
    table = soup.find("table", class_="table-striped")
    rows = table.find_all("tr") if table else []
    tds = {row.find("th").get_text(strip=True): row.find("td").get_text(strip=True) for row in rows if row.find("th") and row.find("td")}
    desc_el = soup.select_one("#product_description ~ p")
    img_el = soup.select_one(".item.active img")
    img_src = img_el.get("src", "") if img_el else ""
    return BookProduct(
        title=listing["title"],
        price=_parse_price(listing["price_raw"]),
        rating=_parse_rating(" ".join(listing["rating_cls"])),
        availability=_parse_availability(tds.get("Availability", "")),
        upc=tds.get("UPC", ""),
        description=desc_el.get_text(strip=True) if desc_el else "",
        image_url=urljoin(product_url, img_src),
        category=category,
        product_url=product_url,
    )


def parse_category_links(html: str, current_url: str) -> list[tuple[str, str]]:
    soup = BeautifulSoup(html, "lxml")
    links: list[tuple[str, str]] = []
    for a in soup.select(".side_categories a"):
        href = a.get("href", "")
        name = a.get_text(strip=True)
        if href and name and name != "Books":
            links.append((name, urljoin(current_url, href)))
    return links


def has_next_page(html: str, current_url: str) -> str | None:
    soup = BeautifulSoup(html, "lxml")
    next_el = soup.select_one("li.next a")
    if next_el:
        href = next_el.get("href", "")
        return urljoin(current_url, href)
    return None
