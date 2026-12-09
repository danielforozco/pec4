# Punto entrada de la API de Catalogo Digital
import sqlite3
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from typing import List, Optional, AsyncGenerator
from app import logic
from app.modelos import Item, ItemEntrada

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # crea la tabla SQLite al iniciar la aplicación si no existe
    logic.iniciar_db()
    yield

app = FastAPI(title="API de Catalogo Digital", description="API para gestionar un catalogo digital de items.", version="1.0.0", lifespan=lifespan)

@app.post("/items/", response_model=Item, status_code=201)
def crear_item(item: ItemEntrada) -> Item:
    # endpoint para crear un nuevo item en el catalogo digital
    try:
        return logic.crear(item)
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Error al crear el item: {e}")

@app.get("/items/", response_model=List[Item])
def listar_items() -> List[Item]:
    # endpoint para listar todos los items del catalogo digital
    try:
        return logic.listar()
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Error al listar los items: {e}")

@app.get("/items/{item_id}", response_model=Optional[Item])
def obtener_item(item_id: int) -> Optional[Item]:
    # endpoint para obtener un item del catalogo digital por su id
    try:
        item = logic.obtener_por_id(item_id)
        if item is None:
            raise HTTPException(status_code=404, detail="Item no encontrado")
        return item
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener el item: {e}")

@app.put("/items/{item_id}", response_model=Optional[Item])
def editar_item(item_id: int, item: ItemEntrada) -> Optional[Item]:
    # endpoint para editar un item existente del catalogo digital por su id
    try:
        item_actualizado = logic.editar(item_id, item)
        if item_actualizado is None:
            raise HTTPException(status_code=404, detail="Item no encontrado")
        return item_actualizado
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Error al editar el item: {e}")

@app.delete("/items/{item_id}", response_model=bool)
def eliminar_item(item_id: int) -> bool:
    # endpoint para eliminar un item del catalogo digital por su id
    try:
        eliminado = logic.eliminar(item_id)
        if not eliminado:
            raise HTTPException(status_code=404, detail="Item no encontrado")
        return eliminado
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"Error al eliminar el item: {e}")

