
def capturar_datos():
    lado=float(input("ingrese la longitud del lado del cuadrado:"))
    return lado

def analizar_datos(lado):
    area=lado*lado
    return area

def mostrar_resultados(lados):
    print("resultados")
    print("el area del cuadrado es:",area)
    
    
    
lado=capturar_datos()
area=analizar_datos(lado)
mostrar_resultados(area)
    