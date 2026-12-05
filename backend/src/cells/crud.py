from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.src.cells.models import Cells


async def get_cells(session: AsyncSession, pillbox_id: int):
    cells = await session.execute(select(Cells).where(Cells.pillbox_id == pillbox_id))
    return cells.scalars().all()

async def default_add_cells(session: AsyncSession, pillbox_id: int):
    created_at = datetime.now(timezone.utc)
    new_cells = []

    for i in range(1,10):

        new_cell = Cells(
            pillbox_id=pillbox_id,
            cell_number=i,
            status='free',
            created_at=created_at
        )
        new_cells.append(new_cell)

    session.add_all(new_cells)
    await session.commit()
    return new_cells
