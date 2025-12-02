def capturar_datos():
    base = float(input("Ingresa la base del triángulo: "))
    altura = float(input("Ingresa la altura del triángulo: "))
    return base, altura

def procesar(base, altura):
    return (base * altura) / 2.0

def mostrar(resultado):
    print(f"Área del triángulo: {resultado}")

base, altura = capturar_datos()
area = procesar(base, altura)
mostrar(area)