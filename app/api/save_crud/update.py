











from fastapi import APIRouter, HTTPException,status

from app.db.repozitories.save_crud.update_record import update_record
from app.schema.save_crud.RecordOut import RecordOut
from app.schema.save_crud.Recrordin import RecordIn




records_router_update = APIRouter(prefix="/api/records", tags=["records"])







@records_router_update.put("/{record_id}", response_model=RecordOut)
async def update(record_id:int, payload: RecordIn):
    result = await update_record(record_id,payload)
    if  result is None:
        
        # Если запись не найдена - выбрасываем 404
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Record with id {record_id} not found"
                )
        
        # Обновляем запись
    
        
        # Теперь updated_record точно не None (или мы уже обработали ошибку)
    return result