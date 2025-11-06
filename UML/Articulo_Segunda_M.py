class ArticuloSegundaMano:
    def __init__(self, id_articulo, titulo, estado, precio_original, precio_venta, vendedor):
        self.id_articulo = id_articulo
        self.titulo = titulo
        self.estado = estado
        self.precio_original = precio_original
        self.precio_venta = precio_venta
        self.vendedor = vendedor

    def calificar(self, calificacion):
        return f"Artículo '{self.titulo}' calificado con {calificacion}/5 estrellas"

    def comprar(self):
        return f"Artículo de segunda mano '{self.titulo}' comprado por {self.precio_venta}€"

    def recomendar(self):
        return f"Artículo '{self.titulo}' recomendado a otros usuarios"