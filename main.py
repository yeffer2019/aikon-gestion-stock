from sql import crear_tabla
import funciones as f


def main():
    crear_tabla()

    # menu
    while True:
        print("\n==============================")
        print("          AIKON SPORT")
        print("   SISTEMA DE GESTIÓN DE STOCK")
        print("==============================")
        print("1. Agregar prenda")
        print("2. Ver prendas")
        print("3. Actualizar prenda (por ID)")
        print("4. Eliminar prenda (por ID)")
        print("5. Buscar prenda (ID, nombre o categoría)")
        print("6. Reporte de bajo stock")
        print("7. Salir")
        opcion = input("Elegí una opción: ").strip()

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
                break
            case _:
                print("la opcion ingresada no es valida")


if __name__ == "__main__":
    main()