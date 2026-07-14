from fastapi import APIRouter

from backend.api.save_crud.create import records_router
from backend.api.save_crud.delete import records_router_delete
from backend.api.save_crud.read import records_router_list
from backend.api.save_crud.update import records_router_update

main_router = APIRouter()


main_router.include_router(records_router)
main_router.include_router(records_router_delete)
main_router.include_router(records_router_list)
main_router.include_router(records_router_update)

