
def capturar_datos():
    pulgadas=float(input("ingrese la cantidad de pulgadas:"))
    return pulgadas

def procesar_datos(pulgadas):
    centimetro=pulgadas*2.54
    return centimetro

def mostrar_resultados(centimetros):
    print("resultado:")
    print("los centimetros son pulgadas:",centimetros)
    
pulgadas=capturar_datos()
centimetros=procesar_datos(pulgadas)
mostrar_resultados(centimetros)
