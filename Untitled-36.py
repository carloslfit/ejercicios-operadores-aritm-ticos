def capturar_datos():
    a = int(input("Ingresa el primer número: "))
    b = int(input("Ingresa el segundo número: "))
    return a, b

def procesar(a, b):
    if b == 0:
        return None
    cociente = a // b
    return cociente

def mostrar(resultado):
    if resultado is None:
        print("No se puede dividir entre cero.")
    else:
        print("El cociente entero es:", resultado)

a, b = capturar_datos()
resultado = procesar(a, b)
mostrar(resultado)
