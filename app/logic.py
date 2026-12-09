# Logica de negocio y registro de errores archivo .log

import logging
import sqlite3
from typing import List, Optional
from app import database
from app.modelos import Item, ItemEntrada

logging.basicConfig(filename="errores.log", level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s")

def iniciar_db() -> None:
    # inicializa la base de datos creando la tabla de items si no existe
    try:
        database.crear_tabla_items()
    except sqlite3.Error as e:
        logging.error(f"Error al crear la tabla de items: {e}")
        raise

def crear(item: ItemEntrada) -> Item:
    # crea un nuevo item en la base de datos y retorna el item con su id asignado
    try:
        return database.insertar_item(item)
    except sqlite3.Error as e:
        logging.error(f"Error al insertar el item: {e}")
        raise

def listar() -> List[Item]:
    # obtiene todos los items de la base de datos y los retorna como una lista de objetos Item
    try:
        return database.obtener_todos_items()
    except sqlite3.Error as e:
        logging.error(f"Error al obtener todos los items: {e}")
        raise

def obtener_por_id(item_id: int) -> Optional[Item]:
    # obtiene un item de la base de datos por su id y lo retorna como un objeto Item, o None si no existe
    try:
        return database.obtener_item_por_id(item_id)
    except sqlite3.Error as e:
        logging.error(f"Error al obtener el item con id {item_id}: {e}")
        raise

    if item is None:
        logging.error(f"Item con id {item_id} no encontrado")
        raise LookupError(f"Item con id {item_id} no encontrado")
    return item

def editar(item_id: int, item: ItemEntrada) -> Optional[Item]:
    # edita un item existente en la base de datos y retorna el item actualizado, o None si no existe
    try:
        item_actualizado = database.actualizar_item(item_id, item)
    except sqlite3.Error as e:
        logging.error(f"Error al obtener el item con id {item_id} para editar: {e}")
        raise

    if item_actualizado is None:
        logging.error(f"Item con id {item_id} no encontrado para editar")
        raise LookupError(f"Item con id {item_id} no encontrado para editar")
    return item_actualizado

def eliminar(item_id: int) -> bool:
    # elimina un item de la base de datos por su id y retorna True si se eliminó, o False si no existe
    try:
        eliminado = database.eliminar_item(item_id)
    except sqlite3.Error as e:
        logging.error(f"Error al eliminar el item con id {item_id}: {e}")
        raise

    if not eliminado:
        logging.error(f"Item con id {item_id} no encontrado para eliminar")
        raise LookupError(f"Item con id {item_id} no encontrado para eliminar")
    return eliminado

