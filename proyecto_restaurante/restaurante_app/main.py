# Importación del servicio principal
from servicios.restaurante import Restaurante
# Importación de los modelos para crear las instancias
from modelos.producto import Producto
# Corrección en la importación de Cliente
from modelos.cliente import Cliente

def ejecutar_sistema() -> None:
    # 1. Instanciar el servicio principal del restaurante
    mi_restaurante = Restaurante("Gourmet Central")

    # 2. Crear al menos dos objetos de tipo Producto (str, float, int, bool)
    platillo_1 = Producto(nombre="Asado de Tira", precio=18.50, stock=15, disponible=True)
    platillo_2 = Producto(nombre="Limonada Imperial", precio=3.25, stock=40, disponible=True)
    platillo_3 = Producto(nombre="Postre Volcán de Chocolate", precio=6.00, stock=0, disponible=False)

    # 3. Crear al menos dos objetos de tipo Cliente (str, int, bool)
    cliente_1 = Cliente(nombre_completo="Carlos Mendoza", edad=34, es_frecuente=True)
    cliente_2 = Cliente(nombre_completo="Ana María Silva", edad=28, es_frecuente=False)

    # 4. Agregar los objetos creados a las listas administradas por el servicio
    mi_restaurante.registrar_producto(platillo_1)
    mi_restaurante.registrar_producto(platillo_2)
    mi_restaurante.registrar_producto(platillo_3)

    mi_restaurante.registrar_cliente(cliente_1)
    mi_restaurante.registrar_cliente(cliente_2)

    # 5. Mostrar la información registrada de forma organizada en la consola
    mi_restaurante.mostrar_reporte_general()

if __name__ == "__main__":
    ejecutar_sistema()