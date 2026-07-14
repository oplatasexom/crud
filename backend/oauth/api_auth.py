from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.responses import RedirectResponse

from backend.config import settings
from backend.oauth.router_auth import (
    create_access_token,
    exchange_code_for_token,
    get_current_user,
    get_user_info,
    get_yandex_auth_url,
    verify_token,
)

example_router = APIRouter(prefix="/auth", tags=["auth"])


def _user_from_cookie(request: Request) -> dict | None:
    token = request.cookies.get("jwt_token")
    if not token:
        return None
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Недействительный токен авторизации",
    )
    try:
        return verify_token(token, credentials_exception)
    except HTTPException:
        return None


@example_router.get("/login")
async def login():
    """Редирект на страницу авторизации Яндекса."""
    return RedirectResponse(url=get_yandex_auth_url())


@example_router.get("/callback")
async def auth_callback(request: Request, code: str = None, error: str = None):
    """Callback от Яндекса: обмен кода на токен, установка cookie сессии."""
    if error:
        raise HTTPException(status_code=400, detail=f"Ошибка авторизации: {error}")
    if not code:
        raise HTTPException(status_code=400, detail="Код авторизации не получен")

    token_data = await exchange_code_for_token(code)
    user_info = await get_user_info(token_data["access_token"])
    jwt_token = create_access_token(
        data={
            "sub": user_info["id"],
            "email": user_info.get("default_email"),
            "name": user_info.get("real_name", user_info.get("display_name")),
            "avatar": user_info.get("default_avatar_id"),
        }
    )
    response = RedirectResponse(url=settings.login_redirect_url)
    response.set_cookie(
        key="jwt_token",
        value=jwt_token,
        httponly=True,
        samesite="lax",
        secure=settings.cookie_secure,
    )
    return response


@example_router.get("/session")
async def auth_session(request: Request):
    """Текущая сессия для SPA: авторизован ли пользователь и его профиль."""
    current_user = _user_from_cookie(request)
    if not current_user:
        return {"authenticated": False}
    return {"authenticated": True, "user": current_user}


@example_router.post("/logout")
async def logout(response: Response):
    response.delete_cookie("jwt_token")
    return {"ok": True}


@example_router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    return {"user": current_user, "message": "Данные получены успешно"}
