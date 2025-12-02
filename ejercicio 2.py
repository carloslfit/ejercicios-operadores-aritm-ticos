#****************zona de funciones******************
def digitar_datos():
    digita_letras=print ("dgite las siguientes opciones: ")
    return digita_letras

def mensaje (texto):
    print(texto)

def procesar_opcion(letra):
 while True:
    mensaje("digita la letra A para actualizar sistema ")
    mensaje("digite la letras E para eliminar catologo ")
    mensaje("digite la letra C para crear productos ")
    mensaje("digita la letra s para salir del ptrograma ")
       
    letra=str(input())
    return letra
      
        
def validar_condiciones(dato):
    if dato=="s" or dato== "s":
        mensaje="finalizo con exito "
        
    elif dato == "A":
        return "sistema actualziado"
    elif dato == "E":
         return "catalogo elimindado"
    elif dato== "C":
         return "producto creado"
    else:
       dato= ("sigue dentro del proceso del DO WHILE")
            
    return mensaje


def imprimir_mensaje(mensaje):
    
    print(mensaje)


#*************codigo principal***********
letra=digitar_datos()
dato=procesar_opcion(letra)
mennsaje_dato = validar_condiciones(dato)
imprimir_mensaje(mennsaje_dato)
     
