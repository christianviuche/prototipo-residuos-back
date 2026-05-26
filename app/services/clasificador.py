from app.core.motor_ia import instancia_ia

def procesar_imagen(contenido_bytes: bytes):
    lista_completa = instancia_ia.analizar_imagen(contenido_bytes)
    
    predicciones_formateadas = []
    
    # Recorremos todos los resultados que arrojó el modelo
    for item in lista_completa:
        predicciones_formateadas.append({
            "categoria": item["label"],
            "confianza": round(item["score"] * 100, 2)
        })
        
    return {
        "predicciones": predicciones_formateadas
    }