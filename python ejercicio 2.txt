def capturar_datos():
    radio=float(input("ingrse el radio:"))
    return radio

def prosesar(radio):
    volumen=(4/3)*3.1416 * (radio **3)
    return volumen

def mostrar(volumen):
    print("el volumen de la esfera es:",volumen)
    
radio=capturar_datos()
volumen=prosesar(radio)
mostrar(volumen)
