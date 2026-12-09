# Operaciones de base de datos SQLite para la API de Catalogo Digital

import sqlite3
from typing import Any, Dict, List, Optional
from app.modelos import Item, ItemEntrada

DB = "catalogo.db"

def conectar_db() -> sqlite3.Connection:
    # establece una conexión a la base de datos SQLite
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row  # permite acceder a las columnas por nombre
    return conn

def crear_tabla_items() -> None:
    # crea la tabla de items en la base de datos si no existe
    sql = """
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        categoria TEXT NOT NULL,
        precio REAL NOT NULL
    )
    """
    with conectar_db() as conn:
        conn.execute(sql)
        conn.commit()   

def insertar_item(item: ItemEntrada) -> Item:
    # inserta un nuevo item en la base de datos y retorna el item con su id asignado
    sql = """
    INSERT INTO items (nombre, descripcion, categoria, precio)
    VALUES (?, ?, ?, ?)
    """
    with conectar_db() as conn:
        cursor = conn.execute(sql, (item.nombre, item.descripcion, item.categoria, item.precio))
        conn.commit()
        nuevo_id = cursor.lastrowid

        if nuevo_id is None:
            raise ValueError("No se pudo insertar el item en la base de datos.")

    return Item(id=nuevo_id, **item.model_dump())

def obtener_todos_items() -> List[Item]:
    # obtiene todos los items de la base de datos y los retorna como una lista de objetos Item
    sql = "SELECT * FROM items"
    with conectar_db() as conn:
        cursor = conn.execute(sql)
        filas = cursor.fetchall()

    return [Item(**dict(fila)) for fila in filas]

def obtener_item_por_id(item_id: int) -> Optional[Item]:
    # obtiene un item de la base de datos por su id y lo retorna como un objeto Item, o None si no existe
    sql = "SELECT * FROM items WHERE id = ?"
    with conectar_db() as conn:
        cursor = conn.execute(sql, (item_id,))
        fila = cursor.fetchone()

    if fila is None:
        return None

    return Item(**dict(fila))

def actualizar_item(item_id: int, item: ItemEntrada) -> Optional[Item]:
    # actualiza un item existente en la base de datos y retorna el item actualizado, o None si no existe
    sql = """
    UPDATE items
    SET nombre = ?, descripcion = ?, categoria = ?, precio = ?
    WHERE id = ?
    """
    with conectar_db() as conn:
        cursor = conn.execute(sql, (item.nombre, item.descripcion, item.categoria, item.precio, item_id))
        conn.commit()

        if cursor.rowcount == 0:
            return None

    return Item(id=item_id, **item.model_dump())

def eliminar_item(item_id: int) -> bool:
    # elimina un item de la base de datos por su id y retorna True si se eliminó, o False si no existe
    sql = "DELETE FROM items WHERE id = ?"
    with conectar_db() as conn:
        cursor = conn.execute(sql, (item_id,))
        conn.commit()

        return cursor.rowcount > 0



