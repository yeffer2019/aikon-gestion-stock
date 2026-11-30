# funciones_sql.py
# Todas las consultas a la base de datos (insertar, buscar, actualizar, eliminar).
# Este archivo no usa input() ni print(): solo habla con la base.

from sql import conectar

# Las consultas usan "?" en lugar de pegar los valores en el texto.
# Así se evita la inyección SQL (que alguien escriba código SQL como dato).


def insertar_producto(nombre, descripcion, cantidad, precio, categoria):
    """Guarda un producto nuevo y devuelve el ID que se le asignó."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) "
            "VALUES (?, ?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio, categoria),
        )
        conexion.commit()
        return cursor.lastrowid  # ID del producto recién insertado
    finally:
        conexion.close()


def obtener_productos():
    """Devuelve una lista con todos los productos, ordenados por ID."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, descripcion, cantidad, precio, categoria "
            "FROM productos ORDER BY id"
        )
        return cursor.fetchall()  # fetchall: trae todas las filas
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
        return cursor.fetchone()  # fetchone: trae una sola fila (o None)
    finally:
        conexion.close()


def buscar_productos_por_texto(campo, texto):
    """Busca por 'nombre' o 'categoria'. Encuentra coincidencias parciales:
    buscar 'remera' encuentra 'remera hit' y 'remera air'."""
    # El nombre de la columna no se puede pasar con "?", por eso se
    # controla que sea uno de los dos permitidos antes de usarlo.
    if campo not in ("nombre", "categoria"):
        raise ValueError("Campo de búsqueda no válido")
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        # LIKE con % antes y después busca el texto en cualquier parte
        cursor.execute(
            f"SELECT id, nombre, descripcion, cantidad, precio, categoria "
            f"FROM productos WHERE {campo} LIKE ? ORDER BY id",
            (f"%{texto}%",),
        )
        return cursor.fetchall()
    finally:
        conexion.close()


def actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria):
    """Cambia todos los datos de un producto. Devuelve True si existía."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE productos SET nombre = ?, descripcion = ?, cantidad = ?, "
            "precio = ?, categoria = ? WHERE id = ?",
            (nombre, descripcion, cantidad, precio, categoria, id_producto),
        )
        conexion.commit()
        return cursor.rowcount > 0  # rowcount: cuántas filas se modificaron
    finally:
        conexion.close()


def eliminar_producto(id_producto):
    """Borra un producto por su ID. Devuelve True si existía."""
    conexion = conectar()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
        conexion.commit()
        return cursor.rowcount > 0
    finally:
        conexion.close()


def obtener_productos_bajo_stock(limite):
    """Devuelve los productos con cantidad igual o menor al límite.
    Salen primero los que tienen menos unidades."""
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