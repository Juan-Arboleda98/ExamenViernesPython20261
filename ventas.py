from datos import ventasRestaurante

def crearVenta():

    idVenta = int(input("ID de la venta: "))
    nombreCliente = input("Nombre del cliente: ")
    numeroMesa = int(input("Número de mesa: "))
    platoPrincipal = input("Plato principal: ")
    valorConsumo = float(input("Valor del consumo: "))
    metodoPago = input("Método de pago: ")
    estadoPedido = input("Estado del pedido: ")

    nuevaVenta = {
        "idVenta": idVenta,
        "nombreCliente": nombreCliente,
        "numeroMesa": numeroMesa,
        "platoPrincipal": platoPrincipal,
        "valorConsumo": valorConsumo,
        "metodoPago": metodoPago,
        "estadoPedido": estadoPedido
    }

    ventasRestaurante.append(nuevaVenta)
    print("Venta registrada")


#def mostrarVentas():

    #for venta in ventasRestaurante:
        #print(venta)
def mostrarVentas():
    

    if not ventasRestaurante:
        print("⚠️ No hay ventas registradas.")
        return

    print("\n📋 LISTA DE VENTAS\n")

    for venta in ventasRestaurante:
        print(f"ID: {venta['idVenta']}")
        print(f"Cliente: {venta['nombreCliente']}")
        print(f"Mesa: {venta['numeroMesa']}")
        print(f"Plato: {venta['platoPrincipal']}")
        print(f"Total: ${venta['valorConsumo']}")
        print(f"Pago: {venta['metodoPago']}")
        print(f"Estado: {venta['estadoPedido']}")
        print("---------------------------")


def ordenarVentas():

    if not ventasRestaurante:
        print("⚠️ No hay ventas registradas para ordenar.")
        return

    ventasRestaurante.sort(key=lambda venta: venta["valorConsumo"])

    print("\n📊 Ventas ordenadas de menor a mayor por valor de consumo:\n")

    for venta in ventasRestaurante:
        print(f"ID: {venta['idVenta']} | Cliente: {venta['nombreCliente']} | Total: ${venta['valorConsumo']}")


def buscarVenta():

    if not ventasRestaurante:
        print("⚠️ No hay ventas registradas.")
        return

    id_buscar = int(input("Ingrese ID venta: "))

    for venta in ventasRestaurante:
        if venta["idVenta"] == id_buscar:

            print("\n✅ Venta encontrada\n")

            print(f"ID Venta: {venta['idVenta']}")
            print(f"Cliente: {venta['nombreCliente']}")
            print(f"Mesa: {venta['numeroMesa']}")
            print(f"Plato: {venta['platoPrincipal']}")
            print(f"Valor consumo: ${venta['valorConsumo']}")
            print(f"Método de pago: {venta['metodoPago']}")
            print(f"Estado del pedido: {venta['estadoPedido']}")
            print("---------------------------")

            return

    print("❌ Venta no encontrada")


def eliminarVenta():

    id_eliminar = int(input("Ingrese ID venta a eliminar: "))

    for venta in ventasRestaurante:
        if venta["idVenta"] == id_eliminar:
            ventasRestaurante.remove(venta)
            print("Venta eliminada")
            return

    print("Venta no encontrada")