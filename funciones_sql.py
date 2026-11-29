from sql import conectar


def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    """Inserta un producto nuevo y devuelve su ID."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) "
            "VALUES (?, ?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio, categoria),
        )
        conexion.commit()
        return cursor.lastrowid
    finally:
        conexion.close()


def obtener_productos():
    """Devuelve todos los productos."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, descripcion, cantidad, precio, categoria "
            "FROM productos ORDER BY id"
        )
        return cursor.fetchall()
    finally:
        conexion.close()


def obtener_producto_por_id(id_producto):
    """Devuelve el producto con ese ID, o None si no existe."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, descripcion, cantidad, precio, categoria "
            "FROM productos WHERE id = ?",
            (id_producto,),
        )
        return cursor.fetchone()
    finally:
        conexion.close()


def buscar_productos_por_texto(campo, texto):
    """Búsqueda opcional por 'nombre' o 'categoria' (coincidencia parcial)."""
    if campo not in ("nombre", "categoria"):
        raise ValueError("Campo de búsqueda no válido")
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            f"SELECT id, nombre, descripcion, cantidad, precio, categoria "
            f"FROM productos WHERE {campo} LIKE ? ORDER BY id",
            (f"%{texto}%",),
        )
        return cursor.fetchall()
    finally:
        conexion.close()


def actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria):
    """Actualiza todos los datos de un producto. Devuelve True si existía."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE productos SET nombre = ?, descripcion = ?, cantidad = ?, "
            "precio = ?, categoria = ? WHERE id = ?",
            (nombre, descripcion, cantidad, precio, categoria, id_producto),
        )
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()


def eliminar_producto(id_producto):
    """Elimina un producto por ID. Devuelve True si existía."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()


def obtener_productos_bajo_stock(limite):
    """Devuelve los productos con cantidad igual o inferior al límite."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, descripcion, cantidad, precio, categoria "
            "FROM productos WHERE cantidad <= ? ORDER BY cantidad, id",
            (limite,),
        )
        return cursor.fetchall()
    finally:
        conexion.close()