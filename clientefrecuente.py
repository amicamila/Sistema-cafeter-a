from base.cliente import Cliente

class ClienteFrecuente(Cliente):
    def __init__(self, nombre, descuento=0.2) :
        super().__init__(nombre)
        self.__descuento = descuento

    def get_descuento(self):
        return self.__descuento

    def __str__(self):
        return f"Cliente frecuente: {self._nombre}, descuento: {self.__descuento*100}%"