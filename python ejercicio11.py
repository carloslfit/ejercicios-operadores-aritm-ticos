
def capturar_datos():
    km=float(input("ingrese la cantidad de kilometros:"))
    return km

def analizar_datos(km):
    millas=km*0.621371
    return millas

def mostrar_resultado(millas):
    print("resultados")
    print("las millas son:",millas)
    
km=capturar_datos()
millas=analizar_datos(km)
mostrar_resultado(millas)
    