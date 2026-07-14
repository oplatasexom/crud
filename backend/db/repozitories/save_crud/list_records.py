from sqlalchemy import select

from backend.db.main_file_db import get_db
from backend.db.model.user import User
from backend.db.repozitories.save_crud.main_save_crud import _to_record_out


async def list_records():
    async for db in get_db():
        result = await db.execute(select(User).order_by(User.id.desc()))
        rows = result.scalars().all()
        return [_to_record_out(row) for row in rows]
