def capturar_datos():
    a=float(input("digita el primer numero"))
    b=float(input("digita el segundo numero"))
    return a,b

def procesar (a,b):
    promedio=(a+b)/2
    return promedio

def mostrar(promedio):
    print("el promedio de los dos numeros es: ",promedio)

a,b=capturar_datos()
promedio= procesar(a,b)
mostrar(promedio)