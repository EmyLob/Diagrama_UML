class Revista:
    def __init__(self, issn, titulo, editorial, fecha_publicacion, categoria, precio):
        self.issn = issn
        self.titulo = titulo
        self.editorial = editorial
        self.fecha_publicacion = fecha_publicacion
        self.categoria = categoria
        self.precio = precio

    def mostrar_info(self):
        return f"Revista: {self.titulo} - Categoría: {self.categoria} - {self.fecha_publicacion}"

    def vender(self):
        return f"Revista '{self.titulo}' vendida por {self.precio}€"

    def consultar_categoria(self):
        return f"Categoría: {self.categoria}"