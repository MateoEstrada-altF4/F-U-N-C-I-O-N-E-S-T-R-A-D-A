#EJERCICIO 4
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def cal(c, p=21):#Declaramos la funcion
    total=c+(c*(p/100))
    return total

#Imprimimos
print(f"IVA por defecto (21%) {cal(100)}")
print(f"IVA por reducido (10%) {cal(100,10)}")

