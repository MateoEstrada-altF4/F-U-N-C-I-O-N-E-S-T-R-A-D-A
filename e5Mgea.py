#EJERCICIO 5
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet
import math
def ac(rad):
    return math.pi *(rad**2)
def vol(rad, alt ):
    return ac(rad)*alt
r=5
h=10
print(f"Area: {ac(r)}")
print(f"Volumen: {vol(r, h)}")

