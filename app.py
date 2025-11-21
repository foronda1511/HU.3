import servicios
import os

# Menú principal
def menu():
    while True:
        print("\n===> MENÚ <===")
        print("Opción 1 -agregar productos.")
        print("Opción 2 -mostrar inventario.")
        print("Opción 3 -buscar producto.")
        print("Opción 4 -actualizar producto.")
        print("opcion 5 -eliminar producto.")
        print("Opción 6 -calcular estadisticas.")
        print("Opción 7 -Guardar CSV")
        print("Opción 8 -Cargar CSV")
        print("Opción 9 -SALIR.\n")

        # Validar entrada numérica
        try:
            opcion = int(input("ingresa la opción deseada: "))
            print()
        except ValueError:
            print("Error: Debes ingresar un número válido.")
            continue

        # Salir del programa
        if opcion == 9:
            print("Hasta luego,regresa pronto.")
            break

        # Opciones del menú
        if opcion == 1:
            servicios.agregar_productos()
        elif opcion == 2:
            servicios.mostrar_inventario()
        elif opcion == 3:
            servicios.buscar_producto()
        elif opcion == 4:
            servicios.actualizar_producto()
        elif opcion == 5:
            servicios.eliminar_producto()
        elif opcion == 6:
            servicios.calcular_estadisticas()
        elif opcion == 7:
            servicios.guardar_csv()
        elif opcion == 8:

            # Pedir y validar ruta del archivo CSV
            ruta = input("Ingresa la ruta del archivo CSV: ").strip()

            # Verificamos si la ruta es válida (archivo existe)
            if os.path.exists(ruta):
                servicios.cargar_csv(ruta)  # Llamamos a cargar_csv pasándole la ruta
            else:
                print("El archivo no existe. Intenta nuevamente.")

        else:
            print("ERROR: esa opcion no existe.")
            continue

menu()