from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import rutas_ia

app = FastAPI(
    title="API de Clasificación de Residuos",
    description="Backend Ultraligero - Inferencia Pura",
    version="1.0.0"
)

# Esto permite que el frontend de React se conecte sin bloqueos de seguridad
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rutas_ia.router, prefix="/api/v1", tags=["IA"])

@app.get("/")
def estado_servidor():
    return {"estado": "Servidor activo"}