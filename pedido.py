from base.clientefrecuente import ClienteFrecuente

class Pedido:
    def __init__(self, cliente):
        self.__cliente = cliente
        self.__productos = []

    def agregarproducto(self, producto):
        self.__productos.append(producto)

    def calcular_precio(self):
        total = sum(p.get_precio() for p in self.__productos)

        if isinstance(self.__cliente, ClienteFrecuente):
            descuento = total* self.__cliente.get_descuento()
            total -= descuento
        return total

    def __str__(self):
        productos_str = "\n".join([str(p) for p in self.__productos])
        return f"{self.__cliente}\n{productos_str}\nTotal: ${self.calcular_precio():.2f} "