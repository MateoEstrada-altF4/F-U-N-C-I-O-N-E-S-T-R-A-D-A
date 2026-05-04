#EJERCICIO 6
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def calMed(n):
    if not n: return 0#CONDICION
    return sum(n)/len(n)

muestra = [10,20,30,40,50]
print(f"La media es {calMed(muestra)}")#IMPRIMIMOS


