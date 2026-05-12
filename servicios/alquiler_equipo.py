# Importación de la clase abstracta Servicio
from clases.servicio import Servicio

# Importación de excepciones
from clases.excepciones import ServicioError


# Clase especializada para alquiler de equipos
class AlquilerEquipo(Servicio):

    # Método sobrescrito
    def calcular_costo(self, duracion):

        # Validación
        if duracion <= 0:
            raise ServicioError(
                "La duración debe ser positiva"
            )

        seguro = 20000

        return (self.tarifa_base * duracion) + seguro

    # Método sobrescrito
    def descripcion(self):

        return "Servicio de alquiler de equipos"