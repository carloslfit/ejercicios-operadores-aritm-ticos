
def capturar_datos():
    largo = float(input("Ingresa la longitud del rectángulo: "))
    ancho = float(input("Ingresa el ancho del rectángulo: "))
    return largo, ancho

def procesar(largo, ancho):
    return largo * ancho

def mostrar(area):
    print("El área del rectángulo es:", area)

largo, ancho = capturar_datos()
area = procesar(largo, ancho)
mostrar(area)
