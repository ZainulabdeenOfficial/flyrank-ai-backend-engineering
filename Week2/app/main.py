from contextlib import asynccontextmanager

from fastapi import FastAPI

from .config import settings
from .postgres_repo import PostgresItemRepository
from .repository import InMemoryItemRepository, ItemRepository
from .routes import router
from .service import ItemService

_repository: ItemRepository | None = None
_service: ItemService | None = None


def get_item_service() -> ItemService:
    return _service


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _repository, _service

    if settings.use_postgres:
        repo = PostgresItemRepository(settings.database_url)
        await repo.connect()
    else:
        repo = InMemoryItemRepository()

    _repository = repo
    _service = ItemService(repo)
    app.state.service = _service

    yield

    await _repository.disconnect()


app = FastAPI(title="A2 Service", lifespan=lifespan)
app.include_router(router)
