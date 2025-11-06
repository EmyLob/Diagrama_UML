# ==========================
#   ZONA PRINCIPAL COMPLETA
# ==========================

# Importar todas las clases
from Usuario import Usuario
from Servidor import Servidor
from Procesador import Procesador
from Indexador import Indexador
from Recolector import Recolector
from Hilo import Hilo
from Editorial import Editorial
from Producto import Producto
from Libro import Libro
from Revista import Revista
from Articulo_Segunda_M import ArticuloSegundaMano
from Novedades import Novedades
from Articulo_Online import ArticuloOnline

def main():
    print("=== SISTEMA DE GESTIÓN EDITORIAL ===\n")
    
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

if __name__ == "__main__":
    main()