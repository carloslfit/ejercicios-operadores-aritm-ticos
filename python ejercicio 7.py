
def capturar_datos():
    celsius = float(input("ingrese grados celsius"))
    return celsius

def procesar (celsius):
    fahrenheit=(celsius * 9/5)+ 32
    return fahrenheit

def mostrar (fahrenheit):
    print("en fahrenheit es:", fahrenheit)
    
celsius= capturar_datos()
fahrenheit= procesar(celsius)
mostrar(fahrenheit)