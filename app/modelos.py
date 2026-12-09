# Modulo de modelos de datos y esquemas de validación para la API de Catalogo Digital

import sqlite3
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field

class Item(BaseModel):

    # modelo base con los datos requeridos para un item del catalogo digital
    nombre: str = Field(..., min_length=1, examples=["The Legend of Zelda"])
    descripcion: str = Field(..., min_length=1, examples=["Juego de aventura y acción desarrollado por Nintendo."])
    categoria: str = Field(..., min_length=1, examples=["Videojuegos"])
    precio: float = Field(..., gt=0, examples=[59.99])

class ItemDB(Item):

    # modelo extendido con el id del item en la base de datos
    id: int = Field(..., examples=[1])

    def to_dict(self) -> Dict[str, Any]:
        # convierte el modelo a un diccionario para facilitar la manipulación de datos
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "categoria": self.categoria,
            "precio": self.precio
        }

