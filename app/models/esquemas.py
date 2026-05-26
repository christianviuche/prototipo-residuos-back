from pydantic import BaseModel
from typing import List

class Prediccion(BaseModel):
    categoria: str
    confianza: float

class ResultadoClasificacion(BaseModel):
    predicciones: List[Prediccion]