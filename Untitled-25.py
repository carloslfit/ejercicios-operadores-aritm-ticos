def capturar_datos():
    a = float(input("Ingresa el numerador: "))
    b = float(input("Ingresa el denominador: "))
    return a, b

def procesar(a, b):
    if b == 0:
        return None 
    return a / b

def mostrar(resultado):
    if resultado is None:
        print("Error: división por cero no es posible realizar la operación.")
    else:
        print(f"Resultado (división): {resultado}")

a, b = capturar_datos()
res = procesar(a, b)
mostrar(res)