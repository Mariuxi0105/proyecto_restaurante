# Importación de las clases necesarias desde el módulo de modelos
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    """Clase de servicio que gestiona los productos y clientes del restaurante."""

    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante: str = nombre_restaurante
        # Listas como tipo de dato compuesto para almacenar objetos
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def registrar_producto(self, nuevo_producto: Producto) -> None:
        """Agrega un objeto Producto a la lista del restaurante."""
        self.lista_productos.append(nuevo_producto)

    def registrar_cliente(self, nuevo_cliente: Cliente) -> None:
        """Agrega un objeto Cliente a la lista del restaurante."""
        self.lista_clientes.append(nuevo_cliente)

    def mostrar_reporte_general(self) -> None:
        """Muestra en consola toda la información registrada de forma organizada."""
        print(f"\n=== REPORTE DE SISTEMA: {self.nombre_restaurante.upper()} ===")
        
        print("\n--- Listado de Productos ---")
        if not self.lista_productos:
            print("No hay productos registrados.")
        for producto in self.lista_productos:
            print(producto)  # Invoca automáticamente al método __str__

        print("\n--- Listado de Clientes Registrados ---")
        if not self.lista_clientes:
            print("No hay clientes registrados.")
        for cliente in self.lista_clientes:
            print(cliente)  # Invoca automáticamente al método __str__
        print("=======================================\n")