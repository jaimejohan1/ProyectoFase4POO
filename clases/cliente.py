# Importación de la clase Entidad
from clases.entidad import Entidad

# Importación de excepciones
from clases.excepciones import ClienteError


# Clase Cliente
class Cliente(Entidad):

    # Constructor
    def __init__(self, nombre, documento, correo):

        # Validación del nombre
        if not nombre.strip():
            raise ClienteError("El nombre no puede estar vacío")

        # Validación del documento
        if len(documento) < 5:
            raise ClienteError("Documento inválido")

        # Validación del correo
        if "@" not in correo:
            raise ClienteError("Correo inválido")

        # Encapsulación de atributos
        self.__nombre = nombre
        self.__documento = documento
        self.__correo = correo

    # Getter del nombre
    def get_nombre(self):
        return self.__nombre

    # Método sobrescrito
    def mostrar_info(self):
        return f"{self.__nombre} - {self.__documento}"