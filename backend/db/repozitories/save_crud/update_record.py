from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from backend.db.main_file_db import get_db
from backend.db.model.user import User
from backend.db.repozitories.save_crud.main_save_crud import _to_record_out
from backend.schema.save_crud.Recrordin import RecordIn


async def update_record(record_id: int, payload: RecordIn):
    async for db in get_db():
        result = await db.execute(select(User).where(User.id == record_id))
        row = result.scalar_one_or_none()
        if row is None:
            return None

        row.name = payload.title.strip()
        row.bio = payload.description.strip()
        row.age = 1 if payload.active else 0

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
