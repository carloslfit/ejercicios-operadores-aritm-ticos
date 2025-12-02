
def capturar_datos():
    horas = float(input("Ingresa un número de horas: "))
    return horas

def procesar(horas):
    return horas * 60

def mostrar(minutos):
    print("Equivale a", minutos, "minutos.")

horas = capturar_datos()
minutos = procesar(horas)
mostrar(minutos)
