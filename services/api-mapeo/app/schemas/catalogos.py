from pydantic import BaseModel
from datetime import datetime


class CatBase(BaseModel):
    id: int
    descripcion: str
