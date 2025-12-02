
def capturar_datos():
    km = float(input("Ingresa la distancia en kilómetros: "))
    return km

def procesar(km):
    return km * 0.621371

def mostrar(millas):
    print("Equivale a", millas, "millas.")

km = capturar_datos()
millas = procesar(km)
mostrar(millas)
