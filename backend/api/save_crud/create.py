from fastapi import APIRouter, Depends, status

from backend.db.repozitories.save_crud.create_record import create_record
from backend.db.repozitories.save_crud.main_save_crud import _require_session
from backend.schema.save_crud.RecordOut import RecordOut
from backend.schema.save_crud.Recrordin import RecordIn

records_router = APIRouter(prefix="/api/records", tags=["records"])


@records_router.post("", response_model=RecordOut, status_code=status.HTTP_201_CREATED)
async def create_record_api(
    payload: RecordIn,
    current_user: dict = Depends(_require_session),
):
    return await create_record(payload)
