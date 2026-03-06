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


def mostrarVentas():

    for venta in ventasRestaurante:
        print(venta)


def ordenarVentas():

    ventasRestaurante.sort(key=lambda venta: venta["valorConsumo"])
    print("Ventas ordenadas")


def buscarVenta():

    id_buscar = int(input("Ingrese ID venta: "))

    for venta in ventasRestaurante:
        if venta["idVenta"] == id_buscar:
            print("Venta encontrada")
            print(venta)
            return

    print("Venta no encontrada")


def eliminarVenta():

    id_eliminar = int(input("Ingrese ID venta a eliminar: "))

    for venta in ventasRestaurante:
        if venta["idVenta"] == id_eliminar:
            ventasRestaurante.remove(venta)
            print("Venta eliminada")
            return

    print("Venta no encontrada")