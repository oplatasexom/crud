from fastapi import APIRouter
from app.oauth.api_auth import  example_router

g = APIRouter()

g.include_router(example_router)

