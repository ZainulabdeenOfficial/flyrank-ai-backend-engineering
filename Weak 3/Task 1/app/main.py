from contextlib import asynccontextmanager

from fastapi import FastAPI

from .auth import UserStore
from .routes import router

_store: UserStore | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _store
    _store = UserStore()
    app.state.store = _store
    yield


app = FastAPI(title="Auth Service", lifespan=lifespan)
app.include_router(router)
