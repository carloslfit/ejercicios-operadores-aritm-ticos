def capturar_datos():
    n1=float(input("digite el primer n1:"))
    n2=float(input("digite el segundo n2:"))
    return n1,n2

def analizar_datos(n1,n2):
    resta=n1-n2
    return resta

def mostrar_resultados(resta):
    print("resultados:")
    print("la resta es:",resta)
    
n1,n2=capturar_datos()
resta=analizar_datos(n1,n2)
mostrar_resultados(resta)
    