from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.src.pillboxes.models import Pillbox

from backend.src.cells.crud import default_add_cells

async def get_pillboxes(session: AsyncSession) -> list[Pillbox]:
    pillboxes = await session.execute(select(Pillbox))
    return pillboxes.scalars().all()


async def get_pillbox(session: AsyncSession, pillbox_id: int) -> Pillbox:
    pillbox = await session.get(Pillbox, pillbox_id)
    if not pillbox:
        return None
    return pillbox


async def add_pillbox(session: AsyncSession,pillbox: Pillbox):
    created_at = datetime.now()
    updated_at = created_at

    new_pillbox = Pillbox(
        name=pillbox.name,
        serial_number=pillbox.serial_number,
        device_token_hash=pillbox.device_token_hash,
        status="available",
        model=pillbox.model,
        last_seen_at=created_at,
        created_at=created_at,
        updated_at=updated_at,
    )
    session.add(new_pillbox)
    await session.commit()
    await session.refresh(new_pillbox)
    await default_add_cells(session, new_pillbox.id)
    return new_pillbox


"""async def change_status_pillbox(session: AsyncSession,prescription_id: Pillbox.id,prescription_status: Prescription.status):
    prescription = await session.get(Pillbox, prescription_id)
    if prescription:
        update_at = datetime.now()
        prescription.updated_at = update_at
        prescription.status = prescription_status
        await session.commit()
        await session.refresh(prescription)
        return prescription
    return None"""


"""async def delete_pillbox(session: AsyncSession,prescription_id: Pillbox.id):
    prescription = await session.get(Pillbox, prescription_id)
    if prescription:
        await session.delete(prescription)
        await session.commit()
        return prescription
    return False"""
