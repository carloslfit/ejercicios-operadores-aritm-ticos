
def capturar_datos():
    precio = float(input("Ingresa el precio del artículo: "))
    return precio

def procesar(precio):
    descuento = precio * 0.10
    precio_final = precio - descuento
    return precio_final

def mostrar(precio_final):
    print("El precio con 10% de descuento es:", precio_final)

precio = capturar_datos()
precio_final = procesar(precio)
mostrar(precio_final)
