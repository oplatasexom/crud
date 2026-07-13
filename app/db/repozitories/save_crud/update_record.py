from fastapi import Depends, HTTPException,status
from sqlalchemy import select

from app.db.repozitories.save_crud.main_save_crud import _require_session, _to_record_out
from app.db.main_file_db import get_db
from app.db.model.user import User
from app.schema.save_crud.Recrordin import RecordIn
from sqlalchemy.exc import IntegrityError

async def update_record(record_id: int,payload: RecordIn,current_user: dict = Depends(_require_session),):
    async for db in get_db():
        result = await db.execute(select(User).where(User.id == record_id))
        row = result.scalar_one_or_none()
        if row is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Запись не найдена",
            )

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