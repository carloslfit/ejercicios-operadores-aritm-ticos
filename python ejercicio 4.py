def capturar_datos():
    radio = float(input("ingrese el radio de la base:"))
    altura = float(input("ingrsese la altura:"))
    return radio,altura

def procesar(radio,altura):
    volumen = 3.1416 * (radio **2)* altura
    return volumen

def mostrar (volumen):
    print("el volumen del cilindro es:",volumen)
    
radio,altura=capturar_datos()
volumen= procesar(radio,altura)
mostrar(volumen)