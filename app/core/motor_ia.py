from transformers import pipeline
from PIL import Image
import io

class MotorIA:
    def __init__(self):
        print("Cargando modelo de Hugging Face en memoria...")
        self.modelo = pipeline("image-classification", model="yangy50/garbage-classification")

    def analizar_imagen(self, contenido_bytes: bytes):
        imagen = Image.open(io.BytesIO(contenido_bytes))
        resultados = self.modelo(imagen)
        return resultados

instancia_ia = MotorIA()