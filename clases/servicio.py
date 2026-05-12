# Importación para clases abstractas
from abc import ABC, abstractmethod

# Importación de excepciones
from clases.excepciones import ServicioError


# Clase abstracta Servicio
class Servicio(ABC):

    # Constructor
    def __init__(self, nombre, tarifa_base):

        # Validación de tarifa
        if tarifa_base <= 0:
            raise ServicioError(
                "La tarifa debe ser mayor que cero"
            )

        self.nombre = nombre
        self.tarifa_base = tarifa_base

    # Método abstracto
    @abstractmethod
    def calcular_costo(self, duracion):
        pass

    # Método abstracto
    @abstractmethod
    def descripcion(self):
        pass