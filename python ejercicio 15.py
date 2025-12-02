def capturar_datos():
    base=float(input("digite la base del paralelogramo:"))
    altura=float(input("digite la altura del paralelogramo:"))
    return base,altura

def analizar_datos(base,altura):
    area=base*altura
    mensaje="el area del paralelograma es:"+ str(area)
    return mensaje

def mostrar_resultados(dato_mensaje):
    print("resultados:")
    print("el area del paralelogramo es:",area)
    

base,altura=capturar_datos()
area=analizar_datos(base,altura)
mostrar_resultados(area)
    