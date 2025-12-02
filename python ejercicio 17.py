
def capturar_datos():
    libras=float(input("digite las libras:"))
    return libras

def analizar_datos(libras):
    kg=libras*0.453592
    return kg

def mostrar_resultados(kg):
    print("resultado:")
    print("los kilogramos son:",kg)
    
libras=capturar_datos()
kg=analizar_datos(libras)
mostrar_resultados(kg)