from uuid import UUID

from .models import Item, ItemCreate, ItemUpdate
from .repository import ItemRepository


class ItemService:
    def __init__(self, repository: ItemRepository) -> None:
        self._repo = repository

    async def list_items(self) -> list[Item]:
        return await self._repo.list_all()

    async def get_item(self, item_id: UUID) -> Item | None:
        return await self._repo.get_by_id(item_id)

    async def create_item(self, data: ItemCreate) -> Item:
        return await self._repo.create(data)

    async def update_item(self, item_id: UUID, data: ItemUpdate) -> Item | None:
        return await self._repo.update(item_id, data)

    async def delete_item(self, item_id: UUID) -> bool:
        return await self._repo.delete(item_id)
