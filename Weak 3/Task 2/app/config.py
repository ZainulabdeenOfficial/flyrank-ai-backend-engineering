from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://books.toscrape.com"
    user_agent: str = "WorkshopScraper/1.0 (+https://github.com/workshop; educational project)"
    request_delay: float = 1.0
    max_pages: int = 50
    output_dir: str = "data"
    output_format: str = "jsonl"


settings = Settings()
