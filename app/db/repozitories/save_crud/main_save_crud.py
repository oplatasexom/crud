
from fastapi import HTTPException, Request,status

from app.db.model.user import User
from app.oauth.router_auth import verify_token
from app.schema.save_crud.RecordOut import RecordOut


def _to_record_out(row: User) -> RecordOut:
    return RecordOut(
        id=row.id,
        title=row.name,
        description=row.bio or "",
        status="Активен" if row.age > 0 else "Неактивен",
        created_at="—",
    )


def _require_session(request: Request) -> dict:
    token = request.cookies.get("jwt_token")
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Сессия отсутствует или истекла",
        )
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Недействительный токен авторизации",
    )
    return verify_token(token, credentials_exception)