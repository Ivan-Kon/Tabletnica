from fastapi import APIRouter

from backend.src.dependencies import SessionDep
from backend.src.cells.crud import get_cells as get_cells_by_pillbox

router = APIRouter(tags = ["cells"], prefix="/cells")

@router.get("/{pillbox_id}")
async def get_cells(session: SessionDep, pillbox_id: int):
    cells = await get_cells_by_pillbox(session, pillbox_id)
    return cells
