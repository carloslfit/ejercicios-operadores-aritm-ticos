def captuar_datos():
    longitud=float(input("ingrese la longitud:"))
    ancho=float(input("ingrese el ancho:"))
    return longitud, ancho

def procesar(longitud,ancho):
    return longitud*ancho

def mostrar(area):
    print("el area del rectangulo es:",area)
    
longitud, ancho=captuar_datos()
area=procesar(longitud,ancho)
mostrar(area)