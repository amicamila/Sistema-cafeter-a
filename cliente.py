class Cliente:
    def __init__(self, nombre):
        self._nombre = nombre
    def get_nombre(self):
        return self._nombre
    def __str__(self):
        return f"Cliente: {self._nombre}"
