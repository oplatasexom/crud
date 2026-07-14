from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.api.__init_ import main_router
from backend.db.main_file_db import create_tables
from backend.oauth.__init_ import g

# Каталог со собранным фронтендом (Vue + Vite): `frontend/dist`.
FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("=== Запуск приложения ===")
    await create_tables()
    print("✅ Таблицы созданы")
    print("=== Приложение готово к работе ===")
    yield
    print("=== Завершение приложения ===")


app = FastAPI(title="CRUD API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API и OAuth роутеры.
app.include_router(main_router)
app.include_router(g)


# --- Отдача собранного SPA (production) ---------------------------------------
# В режиме разработки фронтенд обслуживает Vite (`npm run dev`), а этот блок
# не задействуется. В production сюда монтируется собранный `frontend/dist`.
if (FRONTEND_DIST / "index.html").exists():
    assets_dir = FRONTEND_DIST / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    async def serve_spa(full_path: str):
        """History-fallback: любой не-API путь отдаёт index.html SPA."""
        candidate = FRONTEND_DIST / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(FRONTEND_DIST / "index.html")
