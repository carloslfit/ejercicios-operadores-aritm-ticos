
def capturar_datos():
    radio=float(input("ingrese el radio"))
    altura=float(input("ingrese la altura"))
    return radio,altura

def procesar(radio,altura):
    volumen = (1/3) * 3.1416 * (radio ** 2) * altura
    return volumen

def mostrar (volumen):
   print("el volumen del cono es:",volumen)
    
radio,altura=capturar_datos()
volumen=procesar(radio,altura)
mostrar(volumen)