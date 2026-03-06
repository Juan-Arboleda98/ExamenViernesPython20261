from usuarios import registroUsuario, inicioSesion
from ventas import mostrarVentas, ordenarVentas, buscarVenta, eliminarVenta, crearVenta


def menuVentas():

    while True:

        print("\n--- GESTIÓN DE VENTAS ---")
        print("1. Mostrar ventas")
        print("2. Ordenar ventas")
        print("3. Buscar venta")
        print("4. Eliminar venta")
        print("5. Crear venta")
        print("6. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            mostrarVentas()

        elif opcion == "2":
            ordenarVentas()

        elif opcion == "3":
            buscarVenta()

        elif opcion == "4":
            eliminarVenta()

        elif opcion == "5":
            crearVenta()

        elif opcion == "6":
            break


def menuPrincipal():

    while True:

        print("\n--- SISTEMA RESTAURANTE ---")
        print("1. Registrar usuario")
        print("2. Login")
        print("3. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registroUsuario()

        elif opcion == "2":

            if inicioSesion():
                menuVentas()

        elif opcion == "3":
            break


menuPrincipal()