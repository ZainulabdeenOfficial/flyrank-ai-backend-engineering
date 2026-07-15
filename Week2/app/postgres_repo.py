from datetime import datetime, timezone
from uuid import UUID, uuid4

import asyncpg

from .models import Item, ItemCreate, ItemUpdate
from .repository import ItemRepository


class PostgresItemRepository(ItemRepository):
    def __init__(self, dsn: str) -> None:
        self._dsn = dsn
        self._pool: asyncpg.Pool | None = None

    async def connect(self) -> None:
        self._pool = await asyncpg.create_pool(self._dsn, min_size=2, max_size=10)
        async with self._pool.acquire() as conn:
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS items (
                    id UUID PRIMARY KEY,
                    name TEXT NOT NULL,
                    description TEXT,
                    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                )
            """)

    async def disconnect(self) -> None:
        if self._pool:
            await self._pool.close()

    async def list_all(self) -> list[Item]:
        async with self._pool.acquire() as conn:
            rows = await conn.fetch(
                "SELECT id, name, description, created_at FROM items ORDER BY created_at"
            )
            return [
                Item(id=row["id"], name=row["name"], description=row["description"], created_at=row["created_at"])
                for row in rows
            ]

    async def get_by_id(self, item_id: UUID) -> Item | None:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT id, name, description, created_at FROM items WHERE id = $1", item_id
            )
            if not row:
                return None
            return Item(id=row["id"], name=row["name"], description=row["description"], created_at=row["created_at"])

    async def create(self, data: ItemCreate) -> Item:
        item_id = uuid4()
        now = datetime.now(timezone.utc)
        async with self._pool.acquire() as conn:
            await conn.execute(
                "INSERT INTO items (id, name, description, created_at) VALUES ($1, $2, $3, $4)",
                item_id, data.name, data.description, now,
            )
            return Item(id=item_id, name=data.name, description=data.description, created_at=now)

    async def update(self, item_id: UUID, data: ItemUpdate) -> Item | None:
        async with self._pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT id, name, description, created_at FROM items WHERE id = $1", item_id
            )
            if not row:
                return None
            update_data = data.model_dump(exclude_unset=True)
            name = update_data.get("name", row["name"])
            description = update_data.get("description", row["description"])
            await conn.execute(
                "UPDATE items SET name = $1, description = $2 WHERE id = $3",
                name, description, item_id,
            )
            return Item(id=item_id, name=name, description=description, created_at=row["created_at"])

    async def delete(self, item_id: UUID) -> bool:
        async with self._pool.acquire() as conn:
            result = await conn.execute("DELETE FROM items WHERE id = $1", item_id)
            return result != "DELETE 0"
