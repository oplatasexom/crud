from fastapi import HTTPException, status
from sqlalchemy import select

from backend.db.main_file_db import get_db
from backend.db.model.user import User


async def delete_record(record_id: int):
    async for db in get_db():
        result = await db.execute(select(User).where(User.id == record_id))
        row = result.scalar_one_or_none()
        if row is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Запись не найдена",
            )
        await db.delete(row)
        await db.commit()
        return None
