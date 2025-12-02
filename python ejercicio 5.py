
def capturar_datos():
    radio=float(input("ingresar el radio:"))
    return radio

def procesar(radio):
    area=3.1416 * (radio**2)
    return area

def mostrar(area):
    print("el area del circulo es:",area)
    
radio = capturar_datos()
area = procesar(radio)
mostrar(area)