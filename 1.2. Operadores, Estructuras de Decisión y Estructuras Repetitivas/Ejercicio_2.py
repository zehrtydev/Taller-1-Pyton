""" Calculadora de descuentos
Crea un programa que calcule el descuento de una compra:
Si el monto es mayor a $100,000: 15% descuento
Si el monto es mayor a $50,000: 10% descuento
Si el monto es mayor a $20,000: 5% descuento
Menor a $20,000: Sin descuento. """

print ("Calculadorar de descuentos")
quince = 15
diez = 10
cinco = 5
valorCompra = float(input("Ingrese el valor de su compra:"))
if valorCompra >= 100000:
    print ("su descuento es del 15%, valor a pagar:",round(valorCompra * (1 - quince / 100)))
elif valorCompra >=50000:
    print ("Su descuento es del 10%, valor a pagar:",round(valorCompra * (1 - diez / 100)))
elif valorCompra >=20000:
    print("Su descuento es del 5%, valor a pagar:",round(valorCompra * (1 - cinco / 100)))
else:
    print("No aplica descuento, valor a pagar:",round(valorCompra))