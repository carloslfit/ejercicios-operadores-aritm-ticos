
def capturar_datos():
    radio = float(input("Ingresa el radio del círculo: "))
    return radio

def procesar(radio):
    pi = 3.1416
    return 2 * pi * radio

def mostrar(circunferencia):
    print("La circunferencia es:", circunferencia)

radio = capturar_datos()
circ = procesar(radio)
mostrar(circ)
