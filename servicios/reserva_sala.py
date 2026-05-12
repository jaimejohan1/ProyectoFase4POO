# Importación de la clase abstracta Servicio
from clases.servicio import Servicio

# Importación de excepciones
from clases.excepciones import ServicioError


# Clase especializada para reservas de salas
class ReservaSala(Servicio):

    # Método sobrescrito
    def calcular_costo(self, duracion):

        # Validación de duración
        if duracion <= 0:
            raise ServicioError(
                "La duración debe ser positiva"
            )

        return self.tarifa_base * duracion

    # Método sobrescrito
    def descripcion(self):

        return "Servicio de reserva de salas"