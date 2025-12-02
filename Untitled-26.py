def capturar_datos():
        
    a = int(float(input("Ingresa el primer número (se convertirá a entero): ")))
    b = int(float(input("Ingresa el segundo número (se convertirá a entero): ")))
    return a, b

def procesar(a, b):
    if b == 0:
        return None
    return a % b

def mostrar(resultado):
    if resultado is None:
        print("Error: módulo con divisor 0 no permitido.")
    else:
        print(f"Resultado (residuo a % b): {resultado}")

a, b = capturar_datos()
res = procesar(a, b)
mostrar(res)
