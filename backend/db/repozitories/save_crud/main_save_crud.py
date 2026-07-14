from fastapi import HTTPException, Request, status

from backend.db.model.user import User
from backend.oauth.router_auth import verify_token
from backend.schema.save_crud.RecordOut import RecordOut


def _to_record_out(row: User) -> RecordOut:
    """Маппинг ORM-модели User в схему ответа RecordOut."""
    return RecordOut(
        id=row.id,
        title=row.name,
        description=row.bio or "",
        status="Активен" if row.age > 0 else "Неактивен",
        created_at=row.created_at.strftime("%d.%m.%Y %H:%M") if row.created_at else "—",
    )


def _require_session(request: Request) -> dict:
    """FastAPI-зависимость: проверяет JWT-сессию из cookie `jwt_token`.

    Использовать в защищённых эндпоинтах через `Depends(_require_session)`.
    """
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
