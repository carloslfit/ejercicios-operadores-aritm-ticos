
def capturar_datos():
    base=float(input("ingrese la longitud de la base:"))
    ancho=float(input("ingrese el ancho de la base:"))
    altura=float(input("ingrese la altura de la piramide:"))
    return base,ancho,altura

def procesar_datos(base,ancho,altura):
    volumen=(base*ancho*altura)/3
    return volumen

def mostrar_resultados(volumen):
    print("resultados")
    print("el volumen de la piramide es:",volumen)
    
base,ancho,altura=capturar_datos()
volumen=procesar_datos(base,ancho,altura)
mostrar_resultados(volumen)