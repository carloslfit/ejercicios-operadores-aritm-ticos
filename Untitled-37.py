def capturar_datos():
    a = int(input("Ingresa el primer número: "))
    b = int(input("Ingresa el segundo número: "))
    return a, b

def procesar(a, b):
    if b == 0:
        return None
    return a % b == 0

def mostrar(es_multiplo):
    if es_multiplo is None:
        print("No se puede comprobar múltiplos con un divisor igual a cero.")
    elif es_multiplo:
        print("El primer número SÍ es múltiplo del segundo.")
    else:
        print("El primer número NO es múltiplo del segundo.")

a, b = capturar_datos()
es_multiplo = procesar(a, b)
mostrar(es_multiplo)
