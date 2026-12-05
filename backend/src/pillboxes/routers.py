from sys import prefix

from fastapi import APIRouter, HTTPException
from backend.src.dependencies import SessionDep
from backend.src.pillboxes.crud import get_pillboxes, get_pillbox, add_pillbox
from backend.src.pillboxes.schemas import PillboxesOutSchema, PillboxInSchema
from backend.src.pillboxes.connection import discover_esp_devices

router = APIRouter(prefix="/pillboxes", tags=["pillboxes"])
api_router = APIRouter(prefix="/api", tags=["api"])
router.include_router(api_router)

@api_router.get("")
async def api_get_all():
    await discover_esp_devices()

@router.get("", response_model=list[PillboxesOutSchema])
async def get_all(session: SessionDep):
    return await get_pillboxes(session)

@router.get("/{pillbox_id}", response_model=PillboxesOutSchema)
async def get_one(pillbox_id: int, session: SessionDep):
    box = await get_pillbox(session, pillbox_id)
    if box is None:
        raise HTTPException(404, "Pillbox not found")
    return box

@router.post("", response_model=PillboxesOutSchema)
async def add(session: SessionDep, pillbox: PillboxInSchema):
    pillbox = await add_pillbox(session, pillbox)
    return pillbox
