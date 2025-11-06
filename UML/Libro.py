class Libro:
    def __init__(self, isbn, titulo, autor, editorial, año_publicacion, genero, precio):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.editorial = editorial
        self.año_publicacion = año_publicacion
        self.genero = genero
        self.precio = precio

    def mostrar_info(self):
        return f"Libro: {self.titulo} - {self.autor} ({self.año_publicacion}) - Género: {self.genero}"

    def vender(self):
        return f"Libro '{self.titulo}' vendido por {self.precio}€"

    def comprar(self):
        return f"Libro '{self.titulo}' comprado exitosamente"