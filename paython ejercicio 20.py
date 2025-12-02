
def capturar_datos():
    litros=float(input("degite los litros:"))
    return litros

def analizar_datos(litros):
    galones=litros*0.264172
    return galones

def mostrar_resultados(galones):
    print("resultados:")
    print("los galones son:",galones)
    
litros=capturar_datos()
galones=analizar_datos(litros)
mostrar_resultados(galones)
    