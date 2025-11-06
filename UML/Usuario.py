class Usuario:
    def __init__(self, nombre, apellido, n_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.n_cuenta = n_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password

    def enviar_sugerencia(self, sugerencia):
        return f"Sugerencia enviada: {sugerencia}"

    def leer(self, material):
        return f"Leyendo: {material}"

    def vender(self):
        return "Venta realizada"

    def realizar_reclamacion(self, reclamacion):
        return f"Reclamación: {reclamacion}"