
def capturar_datos():
    numero = int(input("Ingresa un número: "))
    return numero

def procesar(numero):
    return numero % 2

def mostrar(residuo):
    if residuo == 0:
        print("El número es PAR")
    else:
        print("El número es IMPAR")

numero = capturar_datos()
residuo = procesar(numero)
mostrar(residuo)
