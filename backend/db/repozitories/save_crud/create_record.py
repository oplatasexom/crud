from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError

from backend.db.main_file_db import get_db
from backend.db.model.user import User
from backend.db.repozitories.save_crud.main_save_crud import _to_record_out
from backend.schema.save_crud.Recrordin import RecordIn


async def create_record(payload: RecordIn):
    async for db in get_db():
        row = User(
            name=payload.title.strip(),
            bio=payload.description.strip(),
            age=1 if payload.active else 0,
            password=f"oauth-record-{datetime.now().timestamp()}",
        )
        db.add(row)
        try:
            await db.commit()
        except IntegrityError:
            await db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Запись с таким названием уже существует",
            )

        await db.refresh(row)
        return _to_record_out(row)
