# Sistema de Gestión de Stock - Aikon Sport

Programa en Python para manejar el inventario de productos de Aikon Sport. Los datos se guardan en una base de datos SQLite (`productos.db`).

## ¿Por qué elegí este tema?

Elegí los productos de Aikon Sport porque es la empresa donde trabajo. Así pude hacer un proyecto parecido a un caso real, con prendas como remeras, buzos y leggings. El reporte de bajo stock me parece útil porque sirve para saber qué prendas hay que reponer.

## Archivos

- `main.py`: el menú principal. Es el que se ejecuta.
- `sql.py`: conecta con la base de datos y crea la tabla.
- `funciones_sql.py`: las consultas a la base (agregar, buscar, actualizar, eliminar).
- `funciones.py`: pide los datos al usuario, los valida y muestra los resultados.
- `cargar_datos.py`: carga productos de ejemplo (se ejecuta una sola vez).

## Cómo usarlo

1. Poner todos los archivos en la misma carpeta.
2. Cargar los datos de ejemplo (opcional):
   ```
   python cargar_datos.py
   ```
3. Ejecutar el programa:
   ```
   python main.py
   ```

La base de datos se crea sola la primera vez. Para empezar de cero, borrar el archivo `productos.db`.

## Base de datos

Tabla `productos`:

- `id`: número único, se genera solo
- `nombre`: texto, obligatorio
- `descripcion`: texto
- `cantidad`: número entero, obligatorio
- `precio`: número, obligatorio
- `categoria`: texto

## Qué puede hacer

1. Agregar un producto
2. Ver todos los productos
3. Actualizar un producto por su ID
4. Eliminar un producto por su ID (pide confirmación)
5. Buscar un producto por ID, nombre o categoría
6. Reporte de bajo stock: muestra los productos con cantidad igual o menor a un límite que elige el usuario
7. Salir

## Validaciones

- El nombre no puede estar vacío ni ser solo números.
- La categoría solo puede tener letras.
- La cantidad tiene que ser un número entero (0 o más).
- El precio tiene que ser mayor a 0.

## Nota

Los nombres y precios de los datos de ejemplo salen de la página de la marca (aikonxmayor.com), con el precio de lista. El stock de los productos de mujer también sale de la página. En las remeras de hombre la página no muestra el stock, así que esas cantidades son inventadas solo para poder probar el programa.