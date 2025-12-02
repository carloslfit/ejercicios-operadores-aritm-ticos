
def capturar_datos():
    dolares=float(input("ingrese dolares"))
    tasa=float(input("ingrese la tasa de cambio (1 dolar= ? euros):"))
    return dolares,tasa

def procesar(dolares,tasa):
    return dolares * tasa

def mostrar(euros):
    print("equivale a euros:",euros)
    
dolares,tasa=capturar_datos()
euros=procesar(dolares,tasa)
mostrar(euros)