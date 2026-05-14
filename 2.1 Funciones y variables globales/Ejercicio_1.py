""" Calculadora de áreas
Crea funciones para calcular el área de:
Cuadrado, usando el lado.
Rectángulo, usando base y altura.
Triángulo, usando base y altura.
Círculo, usando radio y pi = 3.14159 .
Incluye una función de menú que permita al usuario elegir qué área calcular. """

import math
print("Bienvenido a la calculadora de areas")
print("Seleccione el tipo de area a calcular")
print ("-----------------------")
print("1) Area de un Cuadrado")
print("2) Area de un Rectangulo")
print("3) Area de un Triangulo")
print("4) Area de un Circulo")
print ("-----------------------")
option = (input("Seleccione la opcion a realizar(1-4):"))
if option == "1":
    print("Usted ha seleccionado el area de un cuadrado")
    lado1 = float(input("Ingreso el lado1 del cuadrado: "))
    lado2 = float(input("Ingrese el lado2 del cuadrado: "))
    print("El area del cuadrado es:", round(lado1 * lado1))
if option == "2":
    print("Usted ha seleccionado el area de un Rectangulo")
    base = float(input("Ingreso la base del Rectangulo: "))
    altura = float(input("Ingrese la altura del Rectangulo: "))
    print("El area del rectangulo es:", round(base * altura))
if option == "3":
    print("Usted ha seleccionado el area de un Triangulo")
    base = float(input("Ingreso la base del Triangulo: "))
    altura = float(input("Ingrese la altura del Triangulo: "))
    print("El area del triangulo es:", round(base * altura/2))
if option == "4":
    print("Usted ha seleccionado el area de un Circulo")
    radio = float(input("Ingreso el radio del Circulo: "))
    print("El area del Circulo es:", round(math.pi * (radio**2)))