from backend.schema.save_crud.main_scema import Base_safe_model


class RecordOut(Base_safe_model):
    id: int
    title: str
    description: str
    status: str
    created_at: str
