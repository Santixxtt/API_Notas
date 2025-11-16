from fastapi import APIRouter
from app.Schema.notes_schema import NotaCreate, NotaUpdate
from app.Controllers import notes_controller

router = APIRouter(prefix="/notas", tags=["Notas"])

@router.get("/")
def get_notas():
    return notes_controller.obtener_notas()

@router.post("/")
def create_nota(data: NotaCreate):
    return notes_controller.crear_nota(data)

@router.put("/{id}")
def update_nota(id: int, data: NotaUpdate):
    return notes_controller.actualizar_nota(id, data)

@router.delete("/{id}")
def delete_nota(id: int):
    return notes_controller.eliminar_nota(id)
