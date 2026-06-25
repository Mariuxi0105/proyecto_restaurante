# Sistema de Gestión de Restaurante Básica

**Estudiante:** Mariuxi Jessenia Tejada Mayorga
**Asignatura:** Programación Orientada a Objetos - Semana 5  

## Descripción del Sistema
Este proyecto es una aplicación modular en Python que simula la gestión interna y básica de un restaurante. Permite administrar un inventario de productos (platos y bebidas) y un registro de clientes, demostrando los fundamentos de la Programación Orientada a Objetos (POO), la modularización y el tipado de datos estricto.

## Estructura del Proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py     # Define la entidad Producto (atributos y texto descriptivo)
│   └── cliente.py      # Define la entidad Cliente (datos personales y de fidelidad)
├── servicios/
│   ├── __init__.py
│   └── restaurante.py  # Gestiona las listas de los modelos mediante métodos
└── main.py             # Punto de entrada, instanciación y ejecución del programa
```

## Tipos de Datos Utilizados
- **str:** Usado para cadenas de texto descriptivas como nombres de productos y nombres de clientes.
- **float:** Utilizado para manejar valores monetarios precisos como los precios de los platos.
- **int:** Empleado para variables contables enteras como la edad de los clientes y el stock disponible.
- **bool:** Utilizado para banderas lógicas que controlan estados (`disponible`, `es_frecuente`).
- **list (Tipo compuesto):** Usado en la clase servicio para agrupar múltiples objetos de tipo `Producto` y `Cliente`.

## Reflexión sobre las Buenas Prácticas
1. **Identificadores descriptivos:** Usar nombres claros como `lista_productos` en lugar de variables genéricas como `x` o `lista1` permite que cualquier desarrollador entienda el código inmediatamente sin necesidad de documentación redundante.
2. **Tipos de datos adecuados:** Asignar correctamente tipos como `float` a precios evita errores lógicos y de precisión matemática en el software de gestión.
3. **Listas y Modularidad:** Separar el código en carpetas (`modelos` y `servicios`) garantiza un diseño limpio y mantenible. Las listas permiten centralizar objetos de manera dinámica, facilitando futuras búsquedas o filtros en el sistema.
