# sql.py
# Se encarga de la conexión con la base de datos y de crear la tabla.

import sqlite3  # librería de Python para usar bases de datos SQLite

# Nombre del archivo donde se guarda la base de datos
DB_NOMBRE = "productos.db"


def conectar():
    """Abre y devuelve una conexión a la base de datos.
    Si el archivo productos.db no existe, SQLite lo crea solo."""
    return sqlite3.connect(DB_NOMBRE)


def crear_tabla():
    """Crea la tabla 'productos' si todavía no existe."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()  # el cursor es el que ejecuta las consultas
        # IF NOT EXISTS: si la tabla ya existe, no hace nada ni borra datos
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,  -- número único, se genera solo
                nombre TEXT NOT NULL,                  -- obligatorio
                descripcion TEXT,                      -- opcional
                cantidad INTEGER NOT NULL,             -- obligatorio
                precio REAL NOT NULL,                  -- obligatorio
                categoria TEXT                         -- opcional
            )
            """
        )
        conexion.commit()  # guarda los cambios en la base
    finally:
        # finally se ejecuta siempre: así la conexión se cierra aunque haya error
        conexion.close()