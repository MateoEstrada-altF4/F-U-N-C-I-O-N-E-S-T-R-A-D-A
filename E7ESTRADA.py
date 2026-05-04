#EJERCICIO 7
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def lista(numeros):#DEFINIMOS LA FUNCION
    return [n**2 for n in numeros]
#IMPRIMIMOS
print("NUMEROS 1, 2, 3, 4")
print(f"Cuadrados:  {lista([1,2,3,4])}")
