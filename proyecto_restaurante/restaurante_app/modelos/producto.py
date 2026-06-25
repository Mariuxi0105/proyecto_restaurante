class Producto:
    """Clase que representa un producto (plato o bebida) del restaurante."""

    def __init__(self, nombre: str, precio: float, stock: int, disponible: bool):
        # Atributos con tipos de datos básicos e identificadores descriptivos
        self.nombre: str = nombre
        self.precio: float = precio
        self.stock: int = stock
        self.disponible: bool = disponible

    def __str__(self) -> str:
        # Método especial para representar el objeto como texto
        estado: str = "Disponible" if self.disponible else "Agotado"
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.stock} unidades ({estado})"