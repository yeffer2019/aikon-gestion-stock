from sql import crear_tabla
from funciones_sql import insertar_producto, obtener_productos

# Productos de Aikon Sport (aikonxmayor.com)
# Formato: (nombre, descripcion, cantidad, precio, categoria)
#
# Nombres y precios: son los que muestra la web (precio de lista, sin el
# descuento por pago en efectivo).
# Cantidades: las de mujer salen de la web (0 = "Sin stock", campera bora = 3).
# Las de las remeras de hombre son ESTIMADAS, porque la web no las muestra.
productos_ejemplo = [
    # --- Mujer ---
    ("top sporty", "Top de lycra, espalda nadadora, sujeción alta", 0, 10800, "tops"),
    ("biker ren", "Biker de lycra morley, cintura alta", 0, 15000, "bikers"),
    ("legging lux", "Legging de lycra morley, cintura alta", 0, 17500, "leggings"),
    ("campera bora", "Campera con capucha y cierre, color arena", 3, 24000, "camperas"),
    # --- Hombre ---
    ("remera hit", "Remera deportiva hombre azul", 15, 11000, "remeras"),
    ("remera amboy", "Remera deportiva hombre", 8, 12500, "remeras"),
    ("remera helm", "Remera deportiva hombre negra", 3, 15000, "remeras"),
    ("remera air", "Remera deportiva hombre blanca", 20, 12500, "remeras"),
]

crear_tabla()

if obtener_productos():
    print("La tabla ya tiene datos, no se cargó nada para no duplicar.")
else:
    for producto in productos_ejemplo:
        insertar_producto(*producto)
    print(f"Se cargaron {len(productos_ejemplo)} productos de ejemplo.")