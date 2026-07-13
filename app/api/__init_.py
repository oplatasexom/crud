from fastapi import APIRouter

from app.api.save_crud.create import records_router
from app.api.save_crud.delete import records_router_delete
from app.api.save_crud.read import records_router_list
from app.api.save_crud.update import records_router_update

main_router = APIRouter()


main_router.include_router(records_router)
main_router.include_router(records_router_delete)
main_router.include_router(records_router_list)
main_router.include_router(records_router_update)

