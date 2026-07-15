import csv
import json
import os
from pathlib import Path

from .config import settings
from .models import BookProduct


def save_books(books: list[BookProduct]) -> Path:
    os.makedirs(settings.output_dir, exist_ok=True)
    ext = settings.output_format
    path = Path(settings.output_dir) / f"books.{ext}"

    if ext == "jsonl":
        with open(path, "w", encoding="utf-8") as f:
            for book in books:
                f.write(book.model_dump_json() + "\n")
    elif ext == "json":
        with open(path, "w", encoding="utf-8") as f:
            json.dump([b.model_dump() for b in books], f, indent=2, default=str)
    elif ext == "csv":
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(BookProduct.model_fields.keys()))
            writer.writeheader()
            for book in books:
                writer.writerow(book.model_dump())
    else:
        msg = f"Unsupported format: {ext}"
        raise ValueError(msg)
    return path
