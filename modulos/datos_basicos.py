def capturar_producto():
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")

    nombre = input("Nombre del producto: ").strip()
    while not nombre:
        print("El nombre no puede estar vacío")
        nombre = input("Nombre del producto: ").strip()

    precio = validar_numero_float("Precio ($): ")
    stock = validar_numero_int("Stock disponible: ")
    categoria = input("Categoría: ").strip() or "General"

    producto = {
        'nombre': nombre,
        'precio': precio,
        'stock': stock,
        'categoria': categoria,
        'activo': True
    }

    return producto

def capturar_usuario():
    print("\n--- REGISTRAR NUEVO USUARIO ---")

    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    edad = validar_numero_int("Edad: ")
    email = input("Email: ").strip()

    usuario = {
        'nombre': nombre,
        'apellido': apellido,
        'edad': edad,
        'email': email,
        'tipo': 'Usuario'
    }

    return usuario

def validar_numero_int(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Debe ser un número positivo")
        except ValueError:
            print("Debe ingresar un número entero válido")

def validar_numero_float(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("Debe ser un número positivo")
        except ValueError:
            print("Debe ingresar un número válido")
