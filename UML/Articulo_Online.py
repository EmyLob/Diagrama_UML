class ArticuloOnline:
    def __init__(self, id_articulo, titulo, autor, formato, tamaño_archivo, precio):
        self.id_articulo = id_articulo
        self.titulo = titulo
        self.autor = autor
        self.formato = formato
        self.tamaño_archivo = tamaño_archivo
        self.precio = precio

    def comprar(self):
        return f"Artículo online '{self.titulo}' comprado por {self.precio}€"

    def publicar(self):
        return f"Artículo online '{self.titulo}' publicado en formato {self.formato}"

    def descargar(self):
        return f"Descargando artículo '{self.titulo}' ({self.tamaño_archivo} MB)"