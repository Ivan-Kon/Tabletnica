from typing import Optional

from fastapi import APIRouter

from backend.src.dependencies import SessionDep
from backend.src.events.crud import get_events_by_id as get_events

router = APIRouter(prefix="/events", tags=["events"])

@router.get("")
async def get_event_by_ids(session: SessionDep,patient_id: Optional[int] = None):
    return await get_events(session,patient_id=patient_id)