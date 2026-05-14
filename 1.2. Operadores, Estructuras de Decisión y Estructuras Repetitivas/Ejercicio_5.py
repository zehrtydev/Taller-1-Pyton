""" Menú de opciones
Crea un menú que permita al usuario elegir entre:
1. Sumar dos números
2. Restar dos números
3. Multiplicar dos números
4. Salir
El programa debe continuar mostrando el menú hasta que el usuario elija salir."""

print ("Calculadora")
operando1 = float(input("Ingrese el primer numero a operar: "))
print("Seleccione el tipo de operacion a realizar:")
print ("-------------------")
print("1) Sumar")
print("2) Restar")
print("3) Multiplicar")
print("4) Dividir")
print ("-------------------")
option = (input("Ingrese su operacion (1-4):"))
operando2 = float(input("Ingrese el segundo numero a operar: "))
if option == "1":
    print ("Escogiste la suma de dos numeros, el resultado es:", round(operando1 + operando2))
elif option == "2":
    print ("Escogiste la resta de dos numeros, el resultado es:", round(operando1 - operando2))
elif option == "3":
    print ("Escogiste la multiplicacion de dos numeros, el resultado es:", round(operando1 * operando2))
elif option == "4":
    print ("Escogiste la division de dos numeros, el resultado es: ", round(operando1 / operando2))
else:
    print("Opcion no valida")