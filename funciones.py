import funciones_sql as db


# ---------- Utilidades de entrada ----------

def texto_valido(texto, solo_letras=False):
    """Controla que el texto no sea solo números o símbolos.
    - solo_letras=False: alcanza con que tenga al menos una letra
      (permite nombres como 'pendrive 64gb').
    - solo_letras=True: solo letras y espacios (para categorías)."""
    if solo_letras:
        return all(c.isalpha() or c.isspace() for c in texto)
    return any(c.isalpha() for c in texto)


def pedir_texto(mensaje, obligatorio=True, solo_letras=False, validar=True):
    """Pide un texto por teclado y repite la pregunta mientras esté
    vacío (si es obligatorio) o no sea válido. Ignora los espacios
    al inicio y al final. Con validar=False solo controla que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if not texto:
            if not obligatorio:
                return texto
            print("El texto no puede estar vacio")
            continue
        if not validar or texto_valido(texto, solo_letras):
            return texto
        if solo_letras:
            print("Ingresá solo letras (sin números ni símbolos)")
        else:
            print("El texto no puede ser solo números o símbolos")


def pedir_precio(mensaje):
    """Pide un precio por teclado y repite la pregunta hasta que sea
    un número mayor a 0. Acepta coma o punto como separador decimal."""
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            precio = float(texto)
        except ValueError:
            print("Ingresa un numero mayor a 0")
            continue
        if precio > 0:
            return precio
        print("Ingresa un numero mayor a 0")


def pedir_entero(mensaje, minimo=0):
    """Pide un número entero mayor o igual a 'minimo' y repite
    la pregunta hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        # isdigit(): solo dígitos (rechaza letras, vacío y negativos)
        if texto.isdigit() and int(texto) >= minimo:
            return int(texto)
        print(f"Ingresa un numero entero mayor o igual a {minimo}")


def confirmar(mensaje):
    """Pregunta s/n y repite hasta que responda una de las dos."""
    respuesta = input(f"{mensaje} (s/n): ").strip().lower()
    while respuesta not in ("s", "n"):
        respuesta = input("Respondé con s o n: ").strip().lower()
    return respuesta == "s"


def formato_precio(precio):
    """Muestra el precio sin decimales si es entero (500.0 -> 500)."""
    if precio == int(precio):
        return str(int(precio))
    return f"{precio:.2f}"


# ---------- Presentación ----------

def mostrar_productos(productos):
    """Muestra una lista de productos en forma de tabla."""
    if not productos:
        print("No hay productos para mostrar.")
        return

    print("\n---------------- PRODUCTOS ----------------")
    for id_, nombre, descripcion, cantidad, precio, categoria in productos:
        print(f"ID {id_} | {nombre.capitalize()}")
        print(f"   Categoría: {(categoria or '-').capitalize()}")
        print(f"   Descripción: {descripcion or '-'}")
        print(f"   Cantidad: {cantidad} | Precio: ${formato_precio(precio)}")
    print("-------------------------------------------\n")


# ---------- Opciones del menú ----------

def registrar_producto():
    """Pide los datos de un producto y lo guarda en la base."""
    # Bucle principal: se repite mientras el usuario quiera seguir agregando
    while True:
        nombre = pedir_texto("Ingresa el nombre del producto: ").lower()
        descripcion = pedir_texto("Ingresa la descripción (opcional): ", obligatorio=False)
        cantidad = pedir_entero("Ingresa la cantidad: ")
        precio = pedir_precio("Ingresa el precio: ")
        categoria = pedir_texto("Ingresa la Categoría: ", solo_letras=True).lower()

        id_nuevo = db.insertar_producto(nombre, descripcion, cantidad, precio, categoria)
        print(f"Producto agregado correctamente (ID {id_nuevo}).")

        if not confirmar("¿Querés seguir agregando productos?"):
            break


def visualizar_productos():
    """Muestra todos los productos registrados."""
    mostrar_productos(db.obtener_productos())


def actualizar_producto():
    """Pide un ID y permite modificar los datos del producto."""
    id_producto = pedir_entero("Ingresá el ID del producto a actualizar: ", minimo=1)
    actual = db.obtener_producto_por_id(id_producto)
    if actual is None:
        print("No existe un producto con ese ID.")
        return

    mostrar_productos([actual])
    print("Dejá vacío un campo para mantener el valor actual.")
    _, nombre_a, desc_a, cant_a, precio_a, cat_a = actual

    nombre = input(f"Nombre [{nombre_a}]: ").strip().lower() or nombre_a
    if not texto_valido(nombre):
        print("El nombre no puede ser solo números o símbolos. No se realizaron cambios.")
        return

    descripcion = input(f"Descripción [{desc_a or ''}]: ").strip() or desc_a
    if descripcion and not texto_valido(descripcion):
        print("La descripción no puede ser solo números o símbolos. No se realizaron cambios.")
        return

    cantidad = cant_a
    texto = input(f"Cantidad [{cant_a}]: ").strip()
    if texto:
        if not texto.isdigit():
            print("Cantidad inválida. No se realizaron cambios.")
            return
        cantidad = int(texto)

    precio = precio_a
    texto = input(f"Precio [{formato_precio(precio_a)}]: ").strip().replace(",", ".")
    if texto:
        try:
            precio = float(texto)
        except ValueError:
            print("Precio inválido. No se realizaron cambios.")
            return
        if precio <= 0:
            print("El precio debe ser mayor a 0. No se realizaron cambios.")
            return

    categoria = input(f"Categoría [{cat_a or ''}]: ").strip().lower() or cat_a
    if categoria and not texto_valido(categoria, solo_letras=True):
        print("La categoría debe tener solo letras. No se realizaron cambios.")
        return

    db.actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria)
    print("Producto actualizado correctamente.")


def eliminar_producto():
    """Muestra la lista, pide el ID de un producto y lo elimina."""
    mostrar_productos(db.obtener_productos())
    id_producto = pedir_entero("Ingresá el ID del producto a eliminar: ", minimo=1)

    producto = db.obtener_producto_por_id(id_producto)
    if producto is None:
        print("No existe un producto con ese ID.")
        return

    if confirmar(f"¿Seguro que querés eliminar '{producto[1]}'?"):
        db.eliminar_producto(id_producto)
        print(f"'{producto[1]}' eliminado.")
    else:
        print("Operación cancelada.")


def buscar_producto():
    """Busca productos por ID, por nombre o por categoría."""
    print("\n1. Buscar por ID")
    print("2. Buscar por nombre")
    print("3. Buscar por categoría")
    opcion = input("Elegí una opción: ").strip()

    match opcion:
        case "1":
            id_producto = pedir_entero("Ingresá el ID: ", minimo=1)
            producto = db.obtener_producto_por_id(id_producto)
            if producto is None:
                print("No se encontraron productos")
            else:
                mostrar_productos([producto])
        case "2":
            texto = pedir_texto("Ingresá el nombre a buscar: ", validar=False).lower()
            encontrados = db.buscar_productos_por_texto("nombre", texto)
            if encontrados:
                mostrar_productos(encontrados)
            else:
                print("No se encontraron productos")
        case "3":
            texto = pedir_texto("Ingresá la categoría a buscar: ", validar=False).lower()
            encontrados = db.buscar_productos_por_texto("categoria", texto)
            if encontrados:
                mostrar_productos(encontrados)
            else:
                print("No se encontraron productos")
        case _:
            print("la opcion ingresada no es valida")


def reporte_bajo_stock():
    """Muestra los productos con cantidad igual o inferior a un límite."""
    limite = pedir_entero("Mostrar productos con cantidad igual o inferior a: ")
    productos = db.obtener_productos_bajo_stock(limite)
    if productos:
        print(f"Productos con {limite} unidades o menos:")
    mostrar_productos(productos)
    