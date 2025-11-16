from pydantic import BaseModel

class NotaBase(BaseModel):
    titulo: str
    contenido: str

class NotaCreate(NotaBase):
    pass

class NotaUpdate(NotaBase):
    pass

class NotaResponse(NotaBase):
    id: int
