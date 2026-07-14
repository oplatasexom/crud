from pydantic import Field

from backend.schema.save_crud.main_scema import Base_safe_model




class RecordIn(Base_safe_model):
    title: str = Field(..., min_length=1, max_length=120)
    description: str = Field(default="", max_length=1000)
    active: bool = True