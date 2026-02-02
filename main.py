from modulos.menu import mostrar_menu_principal, ejecutar_opcion
from modulos.gestion_datos import inicializar_sistema

def main():
    """Función principal del sistema"""
    print("="*60)
    print("SISTEMA DE GESTIÓN DE PRODUCTOS".center(60))
    print("="*60)
    print()

    # Inicializar el sistema con datos de ejemplo
    productos, usuarios = inicializar_sistema()

    # Bucle principal del menú
    while True:
        opcion = mostrar_menu_principal()

        if opcion == '0':
            print("\n¡Gracias por usar el sistema!")
            print("="*60)
            break

        ejecutar_opcion(opcion, productos, usuarios)

if __name__ == "__main__":
    main()