





from fastapi import APIRouter

from app.db.repozitories.save_crud.create_record import create_record
from app.schema.save_crud.RecordOut import RecordOut
from fastapi import status

from app.schema.save_crud.Recrordin import RecordIn

records_router= APIRouter(prefix="/api/records", tags=["records"])



@records_router.post("", response_model=RecordOut, status_code=status.HTTP_201_CREATED)
async def create_user_api(payload: RecordIn):
    user= await create_record(payload)
    return user 

   