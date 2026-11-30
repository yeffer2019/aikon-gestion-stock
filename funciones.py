# funciones.py
# Parte "visible" del programa: pide datos al usuario, los valida
# y muestra los resultados. Para guardar o leer datos usa funciones_sql.py.

import funciones_sql as db  # "db" es un nombre corto para no escribir todo


# ---------- Funciones para validar ----------

def nombre_valido(texto):
    """El nombre tiene que tener al menos una letra.
    Así se permite 'remera 2' pero no '1121211'."""
    # any(): alcanza con que haya al menos una letra
    return any(c.isalpha() for c in texto)


def categoria_valida(texto):
    """La categoría tiene que tener solo letras (y espacios)."""
    # Se sacan los espacios y se controla que todo lo que queda sean letras
    return texto.replace(" ", "").isalpha()


# ---------- Funciones para pedir datos ----------

def pedir_nombre(mensaje):
    """Pide un nombre y repite la pregunta hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()  # strip() saca espacios de los costados
        if texto == "":
            print("El texto no puede estar vacio")
        elif not nombre_valido(texto):
            print("El nombre no puede ser solo números o símbolos")
        else:
            return texto


def pedir_categoria(mensaje):
    """Pide una categoría y repite la pregunta hasta que sea válida."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("El texto no puede estar vacio")
        elif not categoria_valida(texto):
            print("La categoría debe tener solo letras")
        else:
            return texto


def pedir_precio(mensaje):
    """Pide un precio y repite hasta que sea un número mayor a 0.
    Acepta coma o punto como separador decimal (1500,50 o 1500.50)."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            precio = float(texto)  # si el texto no es número, falla acá
        except ValueError:
            print("Ingresa un numero mayor a 0")
            continue
        if precio > 0:
            return precio
        print("Ingresa un numero mayor a 0")


def pedir_entero(mensaje):
    """Pide un número entero (0 o más) y repite hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        # isdigit(): True solo si son todos dígitos (rechaza letras, vacío y negativos)
        if texto.isdigit():
            return int(texto)
        print("Ingresa un numero entero (0 o mas)")


def confirmar(mensaje):
    """Hace una pregunta de sí/no. Devuelve True si responde 's'."""
    respuesta = input(f"{mensaje} (s/n): ").strip().lower()
    while respuesta not in ("s", "n"):
        respuesta = input("Respondé con s o n: ").strip().lower()
    return respuesta == "s"


# ---------- Mostrar resultados ----------

def formato_precio(precio):
    """Muestra el precio sin decimales si es entero (500.0 -> 500)."""
    if precio == int(precio):
        return str(int(precio))
    return f"{precio:.2f}"  # si tiene centavos, muestra 2 decimales


def mostrar_productos(productos):
    """Muestra una lista de productos. Cada producto es una tupla
    (id, nombre, descripcion, cantidad, precio, categoria)."""
    if not productos:
        print("No hay productos para mostrar.")
        return

    print("\n---------------- PRODUCTOS ----------------")
    for id_, nombre, descripcion, cantidad, precio, categoria in productos:
        # capitalize(): primera letra en mayúscula (solo al mostrar,
        # en la base los datos quedan en minúscula)
        print(f"ID {id_} | {nombre.capitalize()}")
        print(f"   Categoría: {(categoria or '-').capitalize()}")
        print(f"   Descripción: {descripcion or '-'}")
        print(f"   Cantidad: {cantidad} | Precio: ${formato_precio(precio)}")
    print("-------------------------------------------\n")


# ---------- Opciones del menú ----------

def registrar_producto():
    """Opción 1: pide los datos de un producto y lo guarda en la base."""
    # Se repite mientras el usuario quiera seguir agregando productos
    while True:
        nombre = pedir_nombre("Ingresa el nombre del producto: ").lower()
        # La descripción es opcional, por eso se usa input() directo
        descripcion = input("Ingresa la descripción (opcional): ").strip()
        cantidad = pedir_entero("Ingresa la cantidad: ")
        precio = pedir_precio("Ingresa el precio: ")
        categoria = pedir_categoria("Ingresa la Categoría: ").lower()

        id_nuevo = db.insertar_producto(nombre, descripcion, cantidad, precio, categoria)
        print(f"Producto agregado correctamente (ID {id_nuevo}).")

        if not confirmar("¿Querés seguir agregando productos?"):
            break


def visualizar_productos():
    """Opción 2: muestra todos los productos registrados."""
    mostrar_productos(db.obtener_productos())


def actualizar_producto():
    """Opción 3: busca un producto por ID y deja modificar sus datos.
    Si se deja un campo vacío, se mantiene el valor que ya tenía."""
    id_producto = pedir_entero("Ingresá el ID del producto a actualizar: ")
    actual = db.obtener_producto_por_id(id_producto)
    if actual is None:
        print("No existe un producto con ese ID.")
        return

    mostrar_productos([actual])
    print("Dejá vacío un campo para mantener el valor actual.")
    # Se separan los datos actuales en variables (el _ es el ID, que no cambia)
    _, nombre, descripcion, cantidad, precio, categoria = actual

    # En cada campo: si el usuario escribe algo, se valida y se reemplaza.
    # Si deja vacío, queda el valor actual.
    texto = input(f"Nombre [{nombre}]: ").strip().lower()
    if texto != "":
        if not nombre_valido(texto):
            print("El nombre no puede ser solo números o símbolos. No se realizaron cambios.")
            return
        nombre = texto

    texto = input(f"Descripción [{descripcion}]: ").strip()
    if texto != "":
        descripcion = texto

    texto = input(f"Cantidad [{cantidad}]: ").strip()
    if texto != "":
        if not texto.isdigit():
            print("Cantidad inválida. No se realizaron cambios.")
            return
        cantidad = int(texto)

    texto = input(f"Precio [{formato_precio(precio)}]: ").strip().replace(",", ".")
    if texto != "":
        try:
            precio = float(texto)
        except ValueError:
            print("Precio inválido. No se realizaron cambios.")
            return
        if precio <= 0:
            print("El precio debe ser mayor a 0. No se realizaron cambios.")
            return

    texto = input(f"Categoría [{categoria}]: ").strip().lower()
    if texto != "":
        if not categoria_valida(texto):
            print("La categoría debe tener solo letras. No se realizaron cambios.")
            return
        categoria = texto

    db.actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria)
    print("Producto actualizado correctamente.")


def eliminar_producto():
    """Opción 4: muestra la lista, pide un ID y elimina ese producto
    después de pedir confirmación."""
    mostrar_productos(db.obtener_productos())
    id_producto = pedir_entero("Ingresá el ID del producto a eliminar: ")

    producto = db.obtener_producto_por_id(id_producto)
    if producto is None:
        print("No existe un producto con ese ID.")
        return

    # producto[1] es el nombre
    if confirmar(f"¿Seguro que querés eliminar '{producto[1]}'?"):
        db.eliminar_producto(id_producto)
        print(f"'{producto[1]}' eliminado.")
    else:
        print("Operación cancelada.")


def buscar_producto():
    """Opción 5: busca productos por ID, por nombre o por categoría."""
    print("\n--- BUSCAR PRODUCTO ---")
    print("1. Por ID")
    print("2. Por nombre")
    print("3. Por categoría")
    print("4. Volver al menú")
    opcion = input("Elegí una opción: ").strip()

    match opcion:
        case "1":
            id_producto = pedir_entero("Ingresá el ID: ")
            producto = db.obtener_producto_por_id(id_producto)
            if producto is None:
                print("No se encontraron productos")
            else:
                mostrar_productos([producto])
        case "2":
            # En una búsqueda se puede escribir cualquier cosa (ej: "2"),
            # por eso se usa input() directo
            texto = input("Ingresá el nombre a buscar: ").strip().lower()
            encontrados = db.buscar_productos_por_texto("nombre", texto)
            if texto == "":
                print("No ingresaste nada")
            elif encontrados:
                mostrar_productos(encontrados)
            else:
                print("No se encontraron productos")
        case "3":
            texto = input("Ingresá la categoría a buscar: ").strip().lower()
            encontrados = db.buscar_productos_por_texto("categoria", texto)
            if texto == "":
                print("No ingresaste nada")
            elif encontrados:
                mostrar_productos(encontrados)
            else:
                print("No se encontraron productos")
        case "4":
            return  # vuelve al menú principal sin hacer nada
        case _:
            print("la opcion ingresada no es valida")


def reporte_bajo_stock():
    """Opción 6: muestra los productos con cantidad igual o menor
    a un límite que elige el usuario."""
    limite = pedir_entero("Mostrar productos con cantidad igual o inferior a: ")
    productos = db.obtener_productos_bajo_stock(limite)
    if productos:
        print(f"Productos con {limite} unidades o menos:")
    mostrar_productos(productos)