from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.oauth.router_auth import (
    create_access_token,
    exchange_code_for_token,
    get_current_user,
    get_yandex_auth_url,
    get_user_info,
    verify_token,
)

example_router = APIRouter()
security = HTTPBearer()
STATIC_DIR = Path("app/static")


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


@example_router.get("/")
async def landing_page(request: Request):
    if _user_from_cookie(request):
        return RedirectResponse(url="/dashboard")
    return FileResponse(STATIC_DIR / "index.html")


@example_router.get("/auth")
async def auth_page():
    return FileResponse(STATIC_DIR / "auth.html")


@example_router.get("/dashboard")
async def dashboard_page(request: Request):
    if not _user_from_cookie(request):
        return RedirectResponse(url="/")
    return FileResponse(STATIC_DIR / "dashboard.html")


@example_router.get("/auth/login")
async def login():
    auth_url = get_yandex_auth_url()
    return RedirectResponse(url=auth_url)


@example_router.get("/auth/callback")
async def auth_callback(request: Request, code: str = None, error: str = None):
    if error:
        raise HTTPException(
            status_code=400,
            detail=f"Ошибка авторизации: {error}",
        )
    if not code:
        raise HTTPException(status_code=400, detail="Код авторизации не получен")
    try:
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
        response = RedirectResponse(url="/dashboard")
        response.set_cookie(key="jwt_token", value=jwt_token, httponly=False, samesite="lax")
        return response
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Ошибка при обработке авторизации",
        )


@example_router.get("/auth/session")
async def auth_session(request: Request):
    current_user = _user_from_cookie(request)
    if not current_user:
        return {"authenticated": False}
    return {"authenticated": True, "user": current_user}


@example_router.post("/auth/logout")
async def logout():
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("jwt_token")
    return response


@example_router.get("/auth/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    return {"user": current_user, "message": "Данные получены успешно"}


@example_router.get("/auth/me/cookie")
async def get_me_by_cookie(request: Request):
    current_user = _user_from_cookie(request)
    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Сессия отсутствует или истекла",
        )
    return {"user": current_user}