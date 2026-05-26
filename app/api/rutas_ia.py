from fastapi import APIRouter, UploadFile, File
from app.services.clasificador import procesar_imagen
from app.models.esquemas import ResultadoClasificacion

router = APIRouter()

@router.post("/clasificar", response_model=ResultadoClasificacion)
async def clasificar_residuo(file: UploadFile = File(...)):
    # Leemos la foto que envía el usuario (o React)
    contenido_bytes = await file.read()
    
    # Se la pasamos a nuestra capa de servicios
    resultado = procesar_imagen(contenido_bytes)
    
    return resultado