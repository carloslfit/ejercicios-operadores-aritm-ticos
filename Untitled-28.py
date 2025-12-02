def capturar_datos():
    base = float(input("Ingresa la base del triángulo: "))
    altura = float(input("Ingresa la altura del triángulo: "))
    return base, altura

def procesar(base, altura):
    area = (base * altura) / 2
    return area

def mostrar(area):
    print(f"El área del triángulo es: {area}")

base, altura = capturar_datos()
area = procesar(base, altura)
mostrar(area)
