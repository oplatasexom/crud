from fastapi import APIRouter, Depends, Response, status

from backend.db.repozitories.save_crud.delete_record import delete_record
from backend.db.repozitories.save_crud.main_save_crud import _require_session

records_router_delete = APIRouter(prefix="/api/records", tags=["records"])


@records_router_delete.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_record_api(
    record_id: int,
    current_user: dict = Depends(_require_session),
):
    await delete_record(record_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
