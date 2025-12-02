def capturar_datos():
    num = float(input("Ingresa un número: "))
    return num

def procesar(num):
    return num * num

def mostrar(resultado):
    print(f"El cuadrado es: {resultado}")

num = capturar_datos()
res = procesar(num)
mostrar(res)

