def validar_stock_disponible(producto, cantidad):
    if producto['stock'] >= cantidad:
        return True
    return False

def categorizar_edad(edad):
    if edad < 18:
        return "Menor"
    elif edad >= 18 and edad < 60:
        return "Adulto"
    elif edad >= 60:
        return "Adulto Mayor"
    else:
        return "Desconocido"


def validar_email(email):
    if '@' in email and '.' in email:
        return True
    return False


