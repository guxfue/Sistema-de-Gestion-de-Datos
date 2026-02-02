# ======================================================================
# MÓDULO DE GESTIÓN DE DATOS
# Funciones para gestionar productos, usuarios y mostrar información
# ======================================================================

from modulos.datos_basicos import capturar_producto, capturar_usuario
from modulos.validaciones import categorizar_edad
from modulos.funciones_utiles import formatear_precio

# Roles disponibles en el sistema (tupla inmutable para no ser modificada)
ROLES_SISTEMA = ('Admin', 'Usuario', 'Invitado')

def inicializar_sistema():
    """Inicializa el sistema con productos y usuarios de ejemplo"""
    # Lista de productos de ejemplo con sus atributos
    productos = [
        {'nombre': 'Notebook Generico', 'precio': 850000, 'stock': 15, 'categoria': 'Electrónica', 'activo': True},
        {'nombre': 'Mouse Logitech', 'precio': 25500, 'stock': 50, 'categoria': 'Accesorios', 'activo': True},
        {'nombre': 'Teclado Mecánico', 'precio': 120000, 'stock': 30, 'categoria': 'Accesorios', 'activo': True},
        {'nombre': 'Monitor Samsung 24"', 'precio': 110000, 'stock': 20, 'categoria': 'Electrónica', 'activo': True},
        {'nombre': 'Webcam HD', 'precio': 60000, 'stock': 25, 'categoria': 'Accesorios', 'activo': True}
    ]

    # Lista de usuarios de ejemplo con sus atributos
    usuarios = [
        {'nombre': 'Juan', 'apellido': 'Pérez', 'edad': 28, 'email': 'juan@email.com', 'tipo': 'Admin'},
        {'nombre': 'María', 'apellido': 'González', 'edad': 35, 'email': 'maria@email.com', 'tipo': 'Usuario'},
        {'nombre': 'Carlos', 'apellido': 'Rodríguez', 'edad': 65, 'email': 'carlos@email.com', 'tipo': 'Usuario'}
    ]

    # Mensaje de confirmación
    print("Sistema inicializado con datos de ejemplo")
    return productos, usuarios

def listar_productos(productos):
    """Muestra una lista formateada de todos los productos registrados"""
    print("\n" + "="*80)
    print("LISTA DE PRODUCTOS".center(80))
    print("="*80)

    # Si no hay productos, mostrar mensaje y salir
    if not productos:
        print(" No hay productos registrados")
        return

    # Iterar y mostrar cada producto con sus detalles
    for i, producto in enumerate(productos, 1):
        # Mostrar estado del producto (Activo o Inactivo)
        estado = " Activo" if producto.get('activo', False) else "❌ Inactivo"
        print(f"\n{i}. {producto['nombre']}")
        print(f"    Precio: {formatear_precio(producto['precio'])}")
        print(f"    Stock: {producto['stock']} unidades")
        print(f"    Categoría: {producto['categoria']}")
        print(f"   {estado}")

    print("\n" + "="*80)

def agregar_producto(productos):
    """Captura y agrega un nuevo producto a la lista"""
    # Capturar datos del nuevo producto
    nuevo_producto = capturar_producto()
    # Agregar a la lista de productos
    productos.append(nuevo_producto)
    print(f"\n Producto '{nuevo_producto['nombre']}' agregado exitosamente")

def buscar_producto(productos):
    """Busca productos por nombre (búsqueda parcial sin importar mayúsculas)"""
    # Solicitar nombre a buscar y convertir a minúsculas para búsqueda insensible a mayúsculas
    nombre_buscar = input("\nIngrese el nombre del producto a buscar: ").strip().lower()

    # Buscar productos que contengan el texto ingresado
    encontrados = []
    for producto in productos:
        # Búsqueda parcial (el texto buscado puede estar dentro del nombre)
        if nombre_buscar in producto['nombre'].lower():
            encontrados.append(producto)

    # Mostrar resultados
    if encontrados:
        print(f"\n Se encontraron {len(encontrados)} producto(s):")
        # Mostrar detalles de cada producto encontrado
        for prod in encontrados:
            print(f"\n {prod['nombre']}")
            print(f"    Precio: {formatear_precio(prod['precio'])}")
            print(f"    Stock: {prod['stock']}")
            print(f"     Categoría: {prod['categoria']}")
    else:
        print(f"\n No se encontraron productos con '{nombre_buscar}'")

def eliminar_producto(productos):
    """Elimina un producto de la lista por su número de posición"""
    # Validar que haya productos disponibles
    if not productos:
        print("\n📭 No hay productos para eliminar")
        return

    # Mostrar lista de productos
    listar_productos(productos)

    try:
        # Solicitar número del producto a eliminar
        indice = int(input("\nIngrese el número del producto a eliminar (0 para cancelar): "))

        # Si elige 0, cancelar la operación
        if indice == 0:
            print(" Operación cancelada")
            return

        # Validar que el índice esté dentro del rango
        if 1 <= indice <= len(productos):
            # Remover el producto de la lista (convertir a índice base 0)
            producto_eliminado = productos.pop(indice - 1)
            print(f"\n Producto '{producto_eliminado['nombre']}' eliminado exitosamente")
        else:
            print("\n Número de producto inválido")
    except ValueError:
        # Si no ingresa un número válido
        print("\n Debe ingresar un número válido")

def listar_usuarios(usuarios):
    print("\n" + "="*80)
    print("LISTA DE USUARIOS".center(80))
    print("="*80)

    if not usuarios:
        print(" No hay usuarios registrados")
        return

    for i, usuario in enumerate(usuarios, 1):
        categoria = categorizar_edad(usuario['edad'])
        print(f"\n{i}. {usuario['nombre']} {usuario['apellido']}")
        print(f"    Email: {usuario['email']}")
        print(f"    Edad: {usuario['edad']} años - {categoria}")
        print(f"    Tipo: {usuario['tipo']}")

    print("\n" + "="*80)

def agregar_usuario(usuarios):
    emails_existentes = {u['email'] for u in usuarios}

    nuevo_usuario = capturar_usuario()

    if nuevo_usuario['email'] in emails_existentes:
        print(f"\n  El email {nuevo_usuario['email']} ya está registrado")
        return

    usuarios.append(nuevo_usuario)
    print(f"\n Usuario '{nuevo_usuario['nombre']}' agregado exitosamente")

def categorizar_usuarios(usuarios):
    if not usuarios:
        print("\n No hay usuarios para categorizar")
        return

    menores = []
    adultos = []
    adultos_mayores = []

    for usuario in usuarios:
        categoria = categorizar_edad(usuario['edad'])
        if categoria == "Menor":
            menores.append(usuario)
        elif categoria == "Adulto":
            adultos.append(usuario)
        elif categoria == "Adulto Mayor":
            adultos_mayores.append(usuario)

    print("\n" + "="*80)
    print("CATEGORIZACIÓN DE USUARIOS POR EDAD".center(80))
    print("="*80)
    print(f"\n Menores (< 18 años): {len(menores)}")
    for u in menores:
        print(f"   - {u['nombre']} {u['apellido']} ({u['edad']} años)")

    print(f"\n Adultos (18-59 años): {len(adultos)}")
    for u in adultos:
        print(f"   - {u['nombre']} {u['apellido']} ({u['edad']} años)")

    print(f"\n Adultos Mayores (≥ 60 años): {len(adultos_mayores)}")
    for u in adultos_mayores:
        print(f"   - {u['nombre']} {u['apellido']} ({u['edad']} años)")

    print("\n" + "="*80)

def productos_por_categoria(productos):
    if not productos:
        print("\n No hay productos para categorizar")
        return

    categorias = {}

    for producto in productos:
        categoria = producto['categoria']
        if categoria not in categorias:
            categorias[categoria] = []
        categorias[categoria].append(producto)

    print("\n" + "="*80)
    print("PRODUCTOS POR CATEGORÍA".center(80))
    print("="*80)

    for categoria, prods in categorias.items():
        print(f"\n  {categoria.upper()} ({len(prods)} productos)")
        for prod in prods:
            print(f"   - {prod['nombre']}: {formatear_precio(prod['precio'])} ({prod['stock']} unidades)")

    print("\n" + "="*80)
