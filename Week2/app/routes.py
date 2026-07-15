from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request

from .models import ItemCreate, ItemUpdate
from .service import ItemService

router = APIRouter(prefix="/items", tags=["items"])


async def get_service(request: Request) -> ItemService:
    return request.app.state.service


@router.get("/")
async def list_items(service: ItemService = Depends(get_service)):
    return await service.list_items()


@router.post("/", status_code=201)
async def create_item(data: ItemCreate, service: ItemService = Depends(get_service)):
    return await service.create_item(data)


@router.get("/{item_id}")
async def get_item(item_id: UUID, service: ItemService = Depends(get_service)):
    item = await service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}")
async def update_item(item_id: UUID, data: ItemUpdate, service: ItemService = Depends(get_service)):
    item = await service.update_item(item_id, data)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.delete("/{item_id}", status_code=204)
async def delete_item(item_id: UUID, service: ItemService = Depends(get_service)):
    deleted = await service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
