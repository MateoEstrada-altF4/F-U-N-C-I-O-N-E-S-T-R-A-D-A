#EJERCICIO 9
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def calcular_mcd(a, b):#DEFINIMOS LA FUNCION
    while b:#BUCLE
        a, b = b, a % b
    return a

def calcular_mcm(a, b):#DEFINIMOS LA FUNCION
    return abs(a * b) // calcular_mcd(a, b)

#IMPRIMIMOS
n1, n2 = 24, 36
print(f" MCD de {n1} y {n2} es {calcular_mcd(n1, n2)}")
print(f" MCM de {n1} y {n2} es {calcular_mcm(n1, n2)}")

