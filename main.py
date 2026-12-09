# Punto entrada de la API de Catalogo Digital
from fastapi import FastAPI

app = FastAPI(title="Catalogo Digital API", version="1.0.0", description="API para la gestión de un catálogo digital de productos.")

@app.get("/")
def raiz() -> dict[str, str]:
    # Retorna un mensaje de bienvenida a la API de Catalogo Digital
    return {"mensaje": "Bienvenido a la API de Catalogo Digital"}

