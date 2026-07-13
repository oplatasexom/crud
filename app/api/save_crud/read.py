



from fastapi import APIRouter

from app.db.repozitories.save_crud.list_records import list_records
from app.schema.save_crud.RecordOut import RecordOut


records_router_list = APIRouter(prefix="/api/records", tags=["records"])


@records_router_list.get("", response_model=list[RecordOut])
async def get_user_by_idi():
    user= await list_records()

    return user