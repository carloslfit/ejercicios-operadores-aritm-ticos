
def capturar_datos():
    a = float(input(" Ingresa el primer número: "))
    b = float(input(" Ingresa el segundo número: "))
    return a, b

def procesar(a, b):
    return a + b

def mostrar(resultado):
    print(f"Ej1 - Resultado (suma): {resultado}")

a, b = capturar_datos()
res = procesar(a, b)
mostrar(res)
