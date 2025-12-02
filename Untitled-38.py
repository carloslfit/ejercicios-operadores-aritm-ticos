def capturar_datos():
    a= int(input("digite el primer numero: "))
    b= int(input("digite el segundo numero: "))
    return a,b

def procesar(a,b):
    if a<b:
        return b
    elif a>b:
        return a
    else:
        return None
    
def mostrar(resultado):
    if resultado is None:
        print("ambos son iguales")
    else:
        print("el numero mayor es", resultado)

a,b= capturar_datos()
resultado= procesar(a,b)
mostrar(resultado)
    


    