from abc import ABC, abstractmethod
from datetime import datetime, timezone
from uuid import UUID, uuid4

from .models import Item, ItemCreate, ItemUpdate


class ItemRepository(ABC):

    @abstractmethod
    async def list_all(self) -> list[Item]: ...

    @abstractmethod
    async def get_by_id(self, item_id: UUID) -> Item | None: ...

    @abstractmethod
    async def create(self, data: ItemCreate) -> Item: ...

    @abstractmethod
    async def update(self, item_id: UUID, data: ItemUpdate) -> Item | None: ...

    @abstractmethod
    async def delete(self, item_id: UUID) -> bool: ...

    async def disconnect(self) -> None: ...


class InMemoryItemRepository(ItemRepository):
    def __init__(self) -> None:
        self._items: dict[UUID, Item] = {}

    async def list_all(self) -> list[Item]:
        return list(self._items.values())

    async def get_by_id(self, item_id: UUID) -> Item | None:
        return self._items.get(item_id)

    async def create(self, data: ItemCreate) -> Item:
        now = datetime.now(timezone.utc)
        item = Item(id=uuid4(), name=data.name, description=data.description, created_at=now)
        self._items[item.id] = item
        return item

    async def update(self, item_id: UUID, data: ItemUpdate) -> Item | None:
        item = self._items.get(item_id)
        if not item:
            return None
        update_data = data.model_dump(exclude_unset=True)
        updated = item.model_copy(update=update_data)
        self._items[item_id] = updated
        return updated

    async def delete(self, item_id: UUID) -> bool:
        if item_id not in self._items:
            return False
        del self._items[item_id]
        return True
