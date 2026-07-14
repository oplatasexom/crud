from fastapi import APIRouter, Depends

from backend.db.repozitories.save_crud.list_records import list_records
from backend.db.repozitories.save_crud.main_save_crud import _require_session
from backend.schema.save_crud.RecordOut import RecordOut

records_router_list = APIRouter(prefix="/api/records", tags=["records"])


@records_router_list.get("", response_model=list[RecordOut])
async def list_records_api(current_user: dict = Depends(_require_session)):
    return await list_records()
