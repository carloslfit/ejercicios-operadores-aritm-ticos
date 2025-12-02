
def capturar_datos():
    base=float(input("digite la base:"))
    altura=float(input("digite la altura:"))
    ancho=float(input("digite el ancho:"))
    return base,altura,ancho

def analizar_datos(base,altura,ancho):
    volumen=(base*altura/2)*ancho
    return volumen

def mostrar_resultados(volumen):
    print("mostrar resutados:")
    print("el volumendel del prisma triangular:",volumen)
    
base,altura,ancho=capturar_datos()
volumen=analizar_datos(base,altura,ancho)
mostrar_resultados(volumen)