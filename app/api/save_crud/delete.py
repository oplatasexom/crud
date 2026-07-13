 

from fastapi import APIRouter,status

from app.db.repozitories.save_crud.delete_record import delete_record
from app.schema.save_crud.Recrordin import RecordIn


records_router_delete=APIRouter(prefix="/api/records")


@records_router_delete.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_api(record_id: int):
   result = await delete_record(record_id)