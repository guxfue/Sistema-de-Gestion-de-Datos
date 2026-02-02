# ======================================================================
# MÓDULO DE MENÚ
# Funciones para mostrar interfaces de menú y ejecutar opciones
# ======================================================================

def mostrar_menu_principal():
    """Muestra el menú principal del sistema y solicita una opción"""
    print("\n" + "="*60)
    print("MENÚ PRINCIPAL".center(60))
    print("="*60)
    print("1.  Listar todos los productos")
    print("2.  Agregar nuevo producto")
    print("3.  Buscar producto por nombre")
    print("4.  Eliminar producto")
    print("5.  Gestionar usuarios")
    print("6.  Reporte de productos por categoría")
    print("0.  Salir del sistema")
    print("="*60)

    # Solicitar opción al usuario
    opcion = input("Seleccione una opción: ").strip()
    return opcion

def mostrar_submenu_usuarios():
    """Muestra el submenú de gestión de usuarios"""
    print("\n" + "-"*60)
    print("GESTIÓN DE USUARIOS")
    print("-"*60)
    print("1. Ver todos los usuarios")
    print("2. Agregar nuevo usuario")
    print("3. Categorizar usuarios por edad")
    print("0. Volver al menú principal")
    print("-"*60)

    # Solicitar opción al usuario
    opcion = input("Seleccione una opción: ").strip()
    return opcion

def ejecutar_opcion(opcion, productos, usuarios):
    """Ejecuta la opción del menú seleccionada por el usuario"""
    # Importar funciones de gestión de datos
    from modulos.gestion_datos import (
        listar_productos, agregar_producto, buscar_producto,
        eliminar_producto, listar_usuarios, agregar_usuario, 
        categorizar_usuarios, productos_por_categoria
    )

    # Ejecutar la opción seleccionada
    if opcion == '1':
        listar_productos(productos)  # Opción 1: Listar productos
    elif opcion == '2':
        agregar_producto(productos)  # Opción 2: Agregar producto
    elif opcion == '3':
        buscar_producto(productos)  # Opción 3: Buscar producto
    elif opcion == '4':
        eliminar_producto(productos)  # Opción 4: Eliminar producto
    elif opcion == '5':
        gestionar_usuarios(usuarios)  # Opción 5: Gestionar usuarios
    elif opcion == '6':
        productos_por_categoria(productos)  # Opción 6: Productos por categoría
    elif opcion == '0':
        return  # Opción 0: Salir
    else:
        # Opción no válida
        print("\n Opción no válida. Intente nuevamente.")

    # Pausar antes de volver al menú (excepto si salimos)
    if opcion != '0':
        input("\n⏎ Presione ENTER para volver al menú principal...")

def gestionar_usuarios(usuarios):
    """Muestra el submenú de gestión de usuarios y ejecuta la opción seleccionada"""
    # Importar funciones de gestión de usuarios
    from modulos.gestion_datos import (
        listar_usuarios, agregar_usuario, categorizar_usuarios
    )

    # Bucle del submenú de usuarios
    while True:
        opcion = mostrar_submenu_usuarios()

        # Procesar opción
        if opcion == '0':
            break  # Salir del submenú
        elif opcion == '1':
            listar_usuarios(usuarios)  # Ver todos los usuarios
        elif opcion == '2':
            agregar_usuario(usuarios)  # Agregar nuevo usuario
        elif opcion == '3':
            categorizar_usuarios(usuarios)  # Categorizar por edad
        else:
            print("\n Opción no válida.")

        # Pausar antes de continuar
        if opcion != '0':
            input("\n⏎ Presione ENTER para continuar...")
