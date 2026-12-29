from pydantic import BaseModel


class CatBase(BaseModel):
    id: int
    descripcion: str
