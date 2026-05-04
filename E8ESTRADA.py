#EJERCICIO 8
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def estadisticas(muestra):#DEFINIMOS LA FUNCION
    n = len(muestra)#VARIABLE
    media = sum(muestra) / n#VARIABLE
    varianza = sum((x - media)**2 for x in muestra) / n#VARIABLE
    desviacion = varianza**0.5#VARIABLE
    return {'media': media, 'varianza': varianza, 'desviacion': desviacion}

#IMPRIMIMOS
numeros = [10, 20, 30, 40, 50]
resultado = estadisticas(numeros)
print(f"LAS ESTADISTICAS SON:  {resultado}")

