def clean_title(raw: str) -> str:
    return raw.strip()


def clean_description(raw: str) -> str:
    return " ".join(raw.strip().split())


def clean_price(price: float) -> float:
    return round(price, 2)
