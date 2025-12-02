
def capturar_datos():
    base1=float(input("ingrese la base mayor:"))
    base2=float(input("ingrese la base menor:"))
    altura=float(input("ingrese la altura:"))
    return base1,base2,altura

def procesar(base1,base2,alura):
    area=((base1 + base2) * altura)/ 2
    return area

def mostrar(area):
    print("el area del trapecio es:",area)
    
base1,base2,altura=capturar_datos()
altura=procesar(base1,base2,altura)
mostrar(altura)
     