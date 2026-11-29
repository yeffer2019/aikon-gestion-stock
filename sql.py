import sqlite3

DB_NOMBRE = "productos.db"


def conectar():
    """Devuelve una conexión a la base de datos productos.db."""
    return sqlite3.connect(DB_NOMBRE)


def crear_tabla():
    """Crea la tabla 'productos' si todavía no existe."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
            """
        )
        conexion.commit()
    finally:
        conexion.close()