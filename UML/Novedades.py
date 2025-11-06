class Novedades:
    def __init__(self, id_novedad, titulo, descripcion, fecha_lanzamiento, tipo):
        self.id_novedad = id_novedad
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha_lanzamiento = fecha_lanzamiento
        self.tipo = tipo

    def calificar(self, calificacion):
        return f"Novedad '{self.titulo}' calificada con {calificacion}/5"

    def comprar(self):
        return f"Novedad '{self.titulo}' adquirida"

    def reclasificar(self, nueva_clasificacion):
        self.tipo = nueva_clasificacion
        return f"Novedad reclasificada como: {nueva_clasificacion}"