





from fastapi import Depends
from sqlalchemy import select
from app.db.repozitories.save_crud.main_save_crud import _require_session, _to_record_out
from app.db.main_file_db import get_db
from app.db.model.user import User


async def list_records(current_user: dict = Depends(_require_session)):
    async for db in get_db():
        result = await db.execute(select(User).order_by(User.id.desc()))
        rows = result.scalars().all()
        return [_to_record_out(row) for row in rows]