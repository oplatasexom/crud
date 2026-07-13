from contextlib import asynccontextmanager
from fastapi import FastAPI, status, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.__init_ import main_router 
from app.db.main_file_db import create_tables, delete_tables
import asyncio
from app.oauth.__init_ import g

@asynccontextmanager
async def lifespan(app: FastAPI):
   
    print("=== Запуск приложения ===")
    
   
    await create_tables()
    print("✅ Таблицы созданы")
    
    print("=== Приложение готово к работе ===")
    
   
    yield
    
   
    print("=== Завершение приложения ===")
    
    print("✅ Ресурсы освобождены")

# Создаем приложение
app = FastAPI(title="FIFA API",version="1.0.0",lifespan=lifespan  )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем роутеры
app.include_router(main_router)
app.include_router(g)
app.mount("/static", StaticFiles(directory="app/static"), name="static")
'''app.include_router()'''

