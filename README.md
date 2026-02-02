# Sistema de Gestión de Productos

## 📋 Descripción del Proyecto

Sistema de gestión de productos desarrollado en Python para la evaluación del Módulo 3 del bootcamp Alkemy. Este proyecto implementa un sistema completo que permite gestionar productos y usuarios utilizando estructuras de datos, funciones, control de flujo y modularización.

## 🎯 Objetivos del Proyecto

- Aplicar conocimientos de Python en un proyecto real
- Implementar estructuras de control (if, elif, else, for, while)
- Utilizar funciones personalizadas y recursivas
- Trabajar con estructuras de datos (listas, diccionarios, tuplas, sets)
- Modularizar código en archivos separados
- Validar entradas de usuario
- Gestionar datos de manera eficiente

## 🚀 Funcionalidades Implementadas

### Gestión de Productos
- ✅ Listar todos los productos
- ✅ Agregar nuevos productos
- ✅ Buscar productos por nombre
- ✅ Eliminar productos
- ✅ Agrupar productos por categoría

### Gestión de Usuarios
- ✅ Listar usuarios
- ✅ Agregar nuevos usuarios
- ✅ Categorizar usuarios por edad
- ✅ Validación de emails únicos

## 📁 Estructura del Proyecto

```
proyecto/
│
├── main.py                          # Punto de entrada del sistema
│
├── modulos/                         # Paquete de módulos
│   ├── __init__.py                  # Inicialización del paquete
│   ├── datos_basicos.py             # Captura y validación de datos
│   ├── validaciones.py              # Funciones de validación
│   ├── menu.py                      # Gestión de menús
│   ├── gestion_datos.py             # Gestión de productos y usuarios
│   └── funciones_utiles.py          # Funciones auxiliares
│
└── README.md                        # Documentación
```

## 💻 Instalación y Uso

### Requisitos
- Python 3.7 o superior
- No requiere librerías externas

### Instalación

1. Descarga todos los archivos del proyecto
2. Crea la estructura de carpetas:
   - Carpeta principal: `proyecto/`
   - Subcarpeta: `proyecto/modulos/`
3. Coloca los archivos en sus ubicaciones correspondientes

### Ejecución

```bash
cd proyecto
python main.py
```

## 📖 Guía de Uso

Al ejecutar el sistema, verás el menú principal con opciones para:

1. **Listar productos**: Muestra todos los productos con precio, stock y categoría
2. **Agregar producto**: Permite registrar un nuevo producto
3. **Buscar producto**: Busca productos por nombre
4. **Eliminar producto**: Elimina un producto del sistema
5. **Gestionar usuarios**: Accede al submenú de usuarios
6. **Reporte por categoría**: Agrupa productos por categoría
0. **Salir**: Cierra el sistema

## 🎓 Conceptos de Python Aplicados

### Estructuras de Control
- Condicionales: `if`, `elif`, `else`
- Bucles: `for`, `while`
- Control de flujo: `break`, `continue`

### Estructuras de Datos
- **Listas**: Almacenamiento de productos y usuarios
- **Diccionarios**: Representación de objetos (productos, usuarios)
- **Tuplas**: Roles del sistema (inmutables)
- **Sets**: Validación de emails únicos

### Funciones
- Funciones con parámetros y return
- Funciones recursivas (factorial, fibonacci)
- Variables locales y globales
- Modularización del código

## 📊 Datos de Ejemplo

El sistema incluye datos de ejemplo para facilitar las pruebas:

**Productos:**
- Laptop Generico ($850.000)
- Mouse Logitech ($25.500)
- Teclado Mecánico ($120.000)
- Monitor Samsung 24" ($300.000)
- Webcam HD ($60.000)

**Usuarios:**
- Juan Pérez (28 años, Admin)
- María González (35 años, Usuario)
- Carlos Rodríguez (65 años, Usuario)


