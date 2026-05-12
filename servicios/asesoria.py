# Importación de la clase abstracta Servicio
from clases.servicio import Servicio

# Importación de excepciones
from clases.excepciones import ServicioError


# Clase especializada para asesorías
class AsesoriaEspecializada(Servicio):

    # Método sobrescrito
    def calcular_costo(self, duracion):

        # Validación
        if duracion <= 0:
            raise ServicioError(
                "La duración debe ser positiva"
            )

        recargo = 1.15

        return (self.tarifa_base * duracion) * recargo

    # Método sobrescrito
    def descripcion(self):

        return "Servicio de asesoría especializada"