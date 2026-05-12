# Excepción personalizada para errores relacionados con clientes
class ClienteError(Exception):
    pass


# Excepción personalizada para errores relacionados con servicios
class ServicioError(Exception):
    pass


# Excepción personalizada para errores relacionados con reservas
class ReservaError(Exception):
    pass