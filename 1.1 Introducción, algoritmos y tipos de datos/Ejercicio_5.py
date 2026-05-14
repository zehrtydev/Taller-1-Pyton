""" Calculadora de propina
Crear un programa que calcule la propina en un restaurante.
Requisitos:
Solicitar el monto total de la cuenta
Solicitar el porcentaje de propina deseado (10%, 15%, 20%)
Calcular el monto de la propina
Calcular el total a pagar (cuenta + propina)
Mostrar el desglose completo """

print ("Calculadora de propina")
montoCuenta = float(input("Ingrese el monto de la cuenta:"))
print("Seleccion el porcentaje de propina que desea agregar:")
print ("-------------------")
print("1) 10%")
print("2) 15%")
print("3) 20%")
print ("-------------------")
opcion = (input("Ingrese su opción (1-3): "))
if opcion == "1":
    calculoPropina = montoCuenta * 1.10
    print("Usted a seleccionado una propina del 10%, Valor a pagar:",round(calculoPropina,))
elif opcion == "2":
    calculoPropina = montoCuenta * 1.15
    print("Usted ha seleccionado una propina del 15%, Valor a pagar:",round(calculoPropina,))
elif opcion == "3":
    calculoPropina = montoCuenta * 1.20
    print("Usted ha seleccionado una propina del 20%, Valor a pagar:",round(calculoPropina,))
else:
    calculoPropina = montoCuenta
    print("Usted no ha seleccionado agregar propina.")