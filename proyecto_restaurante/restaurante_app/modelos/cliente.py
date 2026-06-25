class Cliente:
    """Clase que representa a un cliente registrado en el sistema."""

    def __init__(self, nombre_completo: str, edad: int, es_frecuente: bool):
        # Identificadores claros y anotaciones de tipo
        self.nombre_completo: str = nombre_completo
        self.edad: int = edad
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        # Representación en texto del cliente
        tipo_cliente: str = "Cliente VIP/Frecuente" if self.es_frecuente else "Cliente Regular"
        return f"Cliente: {self.nombre_completo} | Edad: {self.edad} years | Tipo: {tipo_cliente}"