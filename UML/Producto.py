class Producto:
    def __init__(self, precio, titulo, autor, editorial, ano_de_edicion, preferencias):
        self.precio = precio
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.ano_de_edicion = ano_de_edicion
        self.preferencias = preferencias

    def vender(self):
        return f"El producto '{self.titulo}' ha sido vendido por {self.precio}€."

    def comprar(self):
        return f"Has comprado '{self.titulo}' del autor {self.autor}."

    def ver_catalogo(self):
        return f"{self.titulo} ({self.autor}) - {self.precio}€"

    def mostrar_info(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Editorial: {self.editorial}, Año: {self.ano_de_edicion}, Precio: {self.precio}€"