
def capturar_datos():
    lado=float(input("digite el lado del del cubo:"))
    return lado

def analizar_datos(lado):
    volumen=lado**3
    return volumen

def mostrar_resultado(volumen):
    print("resultados:")
    print("el volumen del cubo es:",volumen)
    
lado=capturar_datos()
volumen=analizar_datos(lado)
mostrar_resultado(volumen)