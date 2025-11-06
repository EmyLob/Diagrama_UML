
class Usuario:
    def __init__(self, nombre, apellido, n_cuenta, direccion, login, password):
        self.nombre = nombre
        self.apellido = apellido
        self.n_cuenta = n_cuenta
        self.direccion = direccion
        self.login = login
        self.password = password

    def enviar_sugerencia(self, sugerencia):
        return sugerencia

    def leer(self, leer):
        return leer

    def vender(self):
        return "Venta realizada"

    def realizar_reclamacion(self, reclamacion):
        return reclamacion


class Servidor:
    def muestra_pagina(self):
        return "Mostrar página"

    def enviar_sugerencias(self, datos):
        return "Mostrar sugerencia: " + datos

    def datos_compra(self):
        return "Mostrar datos de compra"

    def enviar_datos(self):
        return "Mostrar datos de venta"


class Procesador:
    def mandar_datos_de_venta(self, dato_venta):
        return dato_venta

    def mandar_articulo_online(self, articulo):
        return articulo

    def envia_sugerencia_administrador(self, sug_admi):
        return sug_admi

    def modificar_stock(self, stock):
        return stock

    def realizar_cobro(self, cobro):
        return cobro

    def realizar_pago(self, pago):
        return pago

    def actualiza_catalogo(self, catalogo):
        return catalogo

    def realiza_busqueda(self, busqueda):
        return busqueda


class Indexador:
    def actualiza_almacen(self, almacen):
        return almacen

    def envia_resultado_busqueda(self, resultado):
        return resultado


class Recolector:
    def envia_novedades(self, novedades):
        return novedades


class Hilo:
    def busca_novedades(self, busca):
        return busca


class Editorial:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono

    def vender(self, vender):
        return vender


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


# ==========================
#   ZONA PRINCIPAL COMPLETA
# ==========================

# --- Usuario ---
print("=== USUARIO ===")
obj_usuario = Usuario("Emely", "Lozano", "1093254421", "av_5", "admin", "12345")
print("Nombre:", obj_usuario.nombre)
print("Sugerencia:", obj_usuario.enviar_sugerencia("Recomendación"))
print("Lectura:", obj_usuario.leer("Libro leído"))
print("Venta:", obj_usuario.vender())
print("Reclamación:", obj_usuario.realizar_reclamacion("Reclamación enviada"))
print()

# --- Servidor ---
print("=== SERVIDOR ===")
obj_servidor = Servidor()
print(obj_servidor.enviar_sugerencias("Nueva sugerencia"))
print(obj_servidor.muestra_pagina())
print(obj_servidor.datos_compra())
print(obj_servidor.enviar_datos())
print()

# --- Procesador ---
print("=== PROCESADOR ===")
obj_procesador = Procesador()
print("Datos venta:", obj_procesador.mandar_datos_de_venta("Venta #123"))
print("Artículo online:", obj_procesador.mandar_articulo_online("Libro digital"))
print("Sugerencia administrador:", obj_procesador.envia_sugerencia_administrador("Aumentar stock"))
print("Modificar stock:", obj_procesador.modificar_stock("Stock actualizado"))
print("Cobro:", obj_procesador.realizar_cobro("Pago recibido"))
print("Pago:", obj_procesador.realizar_pago("Pago completado"))
print("Catálogo:", obj_procesador.actualiza_catalogo("Catálogo actualizado"))
print("Búsqueda:", obj_procesador.realiza_busqueda("Resultados encontrados"))
print()

# --- Indexador ---
print("=== INDEXADOR ===")
obj_indexador = Indexador()
print("Almacén:", obj_indexador.actualiza_almacen("Nuevo producto agregado"))
print("Resultado búsqueda:", obj_indexador.envia_resultado_busqueda("Se encontró el producto"))
print()

# --- Recolector ---
print("=== RECOLECTOR ===")
obj_recolector = Recolector()
print("Novedades:", obj_recolector.envia_novedades("Nuevos lanzamientos disponibles"))
print()

# --- Hilo ---
print("=== HILO ===")
obj_hilo = Hilo()
print("Buscar novedades:", obj_hilo.busca_novedades("Buscando novedades del mes"))
print()

# --- Editorial ---
print("=== EDITORIAL ===")
obj_editorial = Editorial("Santillana", "Calle 10 #5", "1234567")
print("Editorial:", obj_editorial.nombre)
print("Venta editorial:", obj_editorial.vender("Venta realizada por la editorial"))
print()

# --- Producto ---
print("=== PRODUCTO ===")
obj_producto = Producto(25.99, "El Quijote", "Cervantes", "Santillana", 2020, "Literatura")
print("Información del producto:", obj_producto.mostrar_info())
print("Catálogo:", obj_producto.ver_catalogo())
print("Compra:", obj_producto.comprar())
print("Venta:", obj_producto.vender())
print()

# --- Libro ---
print("=== LIBRO ===")
obj_libro = Libro("978-84-376-0494-7", "Cien años de soledad", "Gabriel García Márquez", 
                  "Editorial Sudamericana", 1967, "Realismo mágico", 19.99)
print(obj_libro.mostrar_info())
print(obj_libro.vender())
print(obj_libro.comprar())
print()

# --- Revista ---
print("=== REVISTA ===")
obj_revista = Revista("1234-5678", "National Geographic", "National Geographic Society", 
                      "2024-01-15", "Ciencia y Naturaleza", 8.50)
print(obj_revista.mostrar_info())
print(obj_revista.vender())
print(obj_revista.consultar_categoria())
print()

# --- Artículo Segunda Mano ---
print("=== ARTÍCULO SEGUNDA MANO ===")
obj_segunda_mano = ArticuloSegundaMano("SM001", "El Principito", "Buen estado", 
                                       15.00, 9.99, "Usuario123")
print(obj_segunda_mano.calificar(4))
print(obj_segunda_mano.comprar())
print(obj_segunda_mano.recomendar())
print()

# --- Novedades ---
print("=== NOVEDADES ===")
obj_novedades = Novedades("NOV001", "Lanzamiento Especial", "Nueva colección de primavera", 
                          "2024-03-01", "Promoción")
print(obj_novedades.calificar(5))
print(obj_novedades.comprar())
print(obj_novedades.reclasificar("Oferta Limitada"))
print()

# --- Artículo Online ---
print("=== ARTÍCULO ONLINE ===")
obj_online = ArticuloOnline("ONL001", "Guía de Python Avanzado", "Dr. Programador", 
                            "PDF", 2.5, 12.99)
print(obj_online.comprar())
print(obj_online.publicar())
print(obj_online.descargar())
print()

print("=== SISTEMA COMPLETO ===")
print("Todas las clases han sido implementadas y probadas exitosamente.")