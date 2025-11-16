from fastapi import HTTPException
notas = []
contador_id = 1

def obtener_notas():
    return notas

def crear_nota(data):
    global contador_id
    nueva_nota = {
        "id": contador_id,
        "titulo": data.titulo,
        "contenido": data.contenido
    }
    notas.append(nueva_nota)
    contador_id += 1
    return nueva_nota

def actualizar_nota(id: int, data):
    for nota in notas:
        if nota["id"] == id:
            nota["titulo"] = data.titulo
            nota["contenido"] = data.contenido
            return nota
    raise HTTPException(status_code=404, detail="Nota no encontrada")

def eliminar_nota(id: int):
    for nota in notas:
        if nota["id"] == id:
            notas.remove(nota)
            return {"mensaje": "Nota eliminada"}
    raise HTTPException(status_code=404, detail="Nota no encontrada")
