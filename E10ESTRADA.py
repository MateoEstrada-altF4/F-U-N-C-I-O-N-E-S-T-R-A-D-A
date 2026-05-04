#EJERCICIO 10
import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def decimal_a_binario(n):
    return bin(n).replace("0b", "")#PASAMOS DE DECIMAL A BINARIO

def binario_a_decimal(b):#DEFINIMOS LA FUNCION
    return int(str(b), 2)

#DECLARAMOS
num_dec = 15
num_bin = 1111

#IMPRIMIMOS
print(f" {num_dec} a binario es {decimal_a_binario(num_dec)}")
print(f" {num_bin} a decimal es {binario_a_decimal(num_bin)}")

