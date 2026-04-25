class Producto:
    def __init__(self, nombre, precio):
        self.__nombre = nombre
        self.__precio = precio

    def get_precio(self):
        return self.__precio

    def get_nombre(self):
        return self.__nombre

    def __str__(self):
        return f"Producto: {self.__nombre}, Precio: ${self.__precio}"