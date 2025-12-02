def capturar_datos_triangulo():
    base=float(input("digite la base:"))
    altura=float(input("digite la altura:"))
    return base, altura

def calcular_area_triangulo(base,altura):
    return(base*altura)/2
def mostrar_resultado(area):
    print("el area del triangulo es:",area)
    
#programa principal
b,h=capturar_datos_triangulo()   
area=calcular_area_triangulo(b,h) 
mostrar_resultado(area)
    
    