from fastapi import APIRouter
from backend.oauth.api_auth import  example_router

g = APIRouter()

g.include_router(example_router)

