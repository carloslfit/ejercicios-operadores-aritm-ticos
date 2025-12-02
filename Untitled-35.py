def capturar_datos():
    cuenta = float(input("ingresa cantidad de dinero en tu cuenta: "))
    return cuenta

def procesar (cuenta):
    interes = cuenta* 0.05
    cuenta_final = cuenta-interes
    return cuenta_final

def mostrar(cuenta_final):
    print("la cuenta con el interes quedaria en: ",cuenta_final)

cuenta= capturar_datos()
cuenta_final= procesar(cuenta)
mostrar(cuenta_final)
    