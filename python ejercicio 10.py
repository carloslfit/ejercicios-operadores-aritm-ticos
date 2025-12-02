
def capturar_datos():
    largo=float(input("ingrese el largo"))
    ancho=float(input("ingrese el ancho"))
    altura=float(input("ingrese la altura"))
    return largo,ancho,altura

def procesar(largo,ancho,altura):
    return largo*ancho*altura

def mostrar(v):
    print("el volumen del prisma es:",v)
    
largo,ancho,altura=capturar_datos()
v=procesar(largo,ancho,altura)
mostrar(v)