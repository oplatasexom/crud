from fastapi import APIRouter, Depends, HTTPException, status

from backend.db.repozitories.save_crud.main_save_crud import _require_session
from backend.db.repozitories.save_crud.update_record import update_record
from backend.schema.save_crud.RecordOut import RecordOut
from backend.schema.save_crud.Recrordin import RecordIn

records_router_update = APIRouter(prefix="/api/records", tags=["records"])


@records_router_update.put("/{record_id}", response_model=RecordOut)
async def update_record_api(
    record_id: int,
    payload: RecordIn,
    current_user: dict = Depends(_require_session),
):
    result = await update_record(record_id, payload)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись с id {record_id} не найдена",
        )
    return result
