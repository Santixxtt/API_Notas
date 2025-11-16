from fastapi import FastAPI
from app.Routes.notes_routes import router as notas_router
import os

app = FastAPI(title="API de Notas - FastAPI sin DB")

# Registrar las rutas
app.include_router(notas_router)

@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)
