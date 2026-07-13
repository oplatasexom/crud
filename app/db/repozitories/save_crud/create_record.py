




from datetime import datetime

from fastapi import Depends, HTTPException,status
from sqlalchemy.exc import IntegrityError
from app.db.repozitories.save_crud.main_save_crud import _require_session, _to_record_out
from app.db.main_file_db import get_db
from app.db.model.user import User
from app.schema.save_crud.Recrordin import RecordIn


async def create_record(payload: RecordIn, current_user: dict = Depends(_require_session)):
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