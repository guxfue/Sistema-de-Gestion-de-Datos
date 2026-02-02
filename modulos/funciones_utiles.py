def formatear_precio(precio):
    return f"${int(precio):,}".replace(",", ".")

def calcular_promedio(lista_numeros):
    if not lista_numeros:
        return 0
    return sum(lista_numeros) / len(lista_numeros)

def capitalizar_palabras(texto):
    return ' '.join(palabra.capitalize() for palabra in texto.split())

def validar_rango(valor, minimo, maximo):
    return minimo <= valor <= maximo

def truncar_texto(texto, longitud_max=50):
    if len(texto) <= longitud_max:
        return texto
    return texto[:longitud_max-3] + "..."

def obtener_estadisticas(productos):
    if not productos:
        return {
            'total': 0,
            'activos': 0,
            'stock_total': 0,
            'valor_total': 0
        }

    activos = sum(1 for p in productos if p.get('activo', False))
    stock_total = sum(p['stock'] for p in productos)
    valor_total = sum(p['precio'] * p['stock'] for p in productos)

    return {
        'total': len(productos),
        'activos': activos,
        'stock_total': stock_total,
        'valor_total': valor_total
    }
