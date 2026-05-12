# Importación de herramientas para clases abstractas
from abc import ABC, abstractmethod


# Clase abstracta general del sistema
class Entidad(ABC):

    # Método abstracto obligatorio
    @abstractmethod
    def mostrar_info(self):
        pass