import pyfiglet
titulo = pyfiglet.figlet_format("Mateo Estrada")
print(titulo)#TITULO CON Pyfiglet

def fact(n):#Declaramos la funcion

    resultado= 1
    for i in range(1,n+1):#FACTORIAL
        resultado*=i
    return resultado
n= int(input("Ingrese un numero entero positivo: "))#Ingresamos el n
print(f"El factorial de es: {fact(n)}")