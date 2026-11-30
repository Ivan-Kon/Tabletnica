from sqlalchemy import select, inspect
from sqlalchemy.ext.asyncio import AsyncSession

from backend.src.events.models import Event


async def get_events_by_id(session: AsyncSession, **ids) -> list[Event]:
    mapper = inspect(Event)
    conds = []
    for k, v in ids.items():
        if v is None:
            continue
        if k not in mapper.columns:
            raise ValueError(
                f"У Event нет колонки '{k}'. Доступно: {list(mapper.columns.keys())}"
            )
        conds.append(mapper.columns[k] == v)

    if not conds:
        return []
    result = await session.scalars(select(Event).where(*conds))
    return list(result.all())


async def get_event_by_ids(session: AsyncSession, pillbox_id: int) -> Event:
    pillbox = await session.get(Event, pillbox_id)
    if not pillbox:
        return None
    return pillbox