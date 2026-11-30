# main.py
# Programa principal. Es el archivo que se ejecuta: muestra el menú
# y llama a la función de cada opción.

from sql import crear_tabla
import funciones as f
import funciones_sql as db


def mostrar_menu():
    """Muestra el menú principal con el resumen del stock."""
    productos = db.obtener_productos()
    total = len(productos)
    # Se cuentan los productos agotados (cantidad 0): p[3] es la cantidad
    agotados = sum(1 for p in productos if p[3] == 0)

    print("\n╔════════════════════════════════════════╗")
    print("║              AIKON SPORT               ║")
    print("║        SISTEMA DE GESTIÓN DE STOCK     ║")
    print("╠════════════════════════════════════════╣")
    print(f"║  Productos registrados: {total:<15}║")
    print(f"║  Productos agotados:    {agotados:<15}║")
    print("╠════════════════════════════════════════╣")
    print("║  1. Agregar producto                   ║")
    print("║  2. Ver productos                      ║")
    print("║  3. Actualizar producto (por ID)       ║")
    print("║  4. Eliminar producto (por ID)         ║")
    print("║  5. Buscar producto                    ║")
    print("║  6. Reporte de bajo stock              ║")
    print("║  7. Salir                              ║")
    print("╚════════════════════════════════════════╝")


def main():
    """Crea la tabla (si hace falta) y repite el menú hasta elegir Salir."""
    crear_tabla()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        # match: ejecuta el bloque que coincide con la opción elegida
        match opcion:
            case "1":
                f.registrar_producto()
            case "2":
                f.visualizar_productos()
            case "3":
                f.actualizar_producto()
            case "4":
                f.eliminar_producto()
            case "5":
                f.buscar_producto()
            case "6":
                f.reporte_bajo_stock()
            case "7":
                print("¡Hasta luego!")
                break  # sale del while y termina el programa
            case _:
                # cualquier otra cosa: se avisa y se vuelve al menú
                print("la opcion ingresada no es valida")
                continue

        # Pausa para que el usuario pueda leer el resultado antes de
        # que el menú vuelva a aparecer
        input("\nPresioná Enter para volver al menú...")


# Esto hace que main() se ejecute solo si corremos este archivo directamente
if __name__ == "__main__":
    main()