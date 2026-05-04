#EJERCICIO 11
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def contar_palabras(cadena):#DEFINIMOS LA FUNCION
    palabras = cadena.lower().split()
    frecuencia = {}
    for p in palabras:#BUCLE
        frecuencia[p] = frecuencia.get(p, 0) + 1
    return frecuencia

def palabra_mas_repetida(diccionario):#DEFINIMOS FUNCION
    palabra = max(diccionario, key=diccionario.get)
    return (palabra, diccionario[palabra])

#DEFINIMOS VARIABLES
texto = "Hola gente, Hola"
dicc = contar_palabras(texto)
top = palabra_mas_repetida(dicc)
#IMPRIMIMOS
print(f" Diccionario: {dicc}")
print(f" Más repetida: {top}")