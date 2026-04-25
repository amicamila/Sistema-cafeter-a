class Cafeteria:
    def __init__(self):
        self.__clientes = []
        self.__productos = []
        self.__pedidos = []

    def agregar_cliente(self, cliente):
        self.__clientes.append(cliente)

    def agregar_producto(self, producto):
        self.__productos.append(producto)

    def agregar_pedido(self, pedido):
        self.__pedidos.append(pedido)

    def mostrarpedidos(self):
        for pedido in self.__pedidos:
            print("---------------------")
            print(pedido)