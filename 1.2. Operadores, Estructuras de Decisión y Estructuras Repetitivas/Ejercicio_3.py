""" Contador de números pares
Escribe un programa que cuente cuántos números pares hay entre 1 y un número dado por el
usuario. """

print ("Contador de numeros pares")
numero = int(input("Ingrese un numero:"))
contador=0
for i in range(1, numero+1):
    if i%2==0:
        contador+=1
print ("Hay", contador, "numeros pares entre 1 y", numero)