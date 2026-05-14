""" Sistema de coordenadas
Crear un programa que maneje puntos en el plano usando tuplas y calcule áreas de triángulos. """
import math
def crearPunto(x, y):
    return (x, y)
def distanciaEntrePuntos(punto1, punto2):
    dx = punto2[0] - punto1[0]
    dy = punto2[1] - punto1[1]
    return round(math.sqrt(dx**2 + dy**2), 2)
def areaTriangulo(punto1, punto2, punto3):
    area = abs((punto1[0] * (punto2[1] - punto3[1]) +
                punto2[0] * (punto3[1] - punto1[1]) +
                punto3[0] * (punto1[1] - punto2[1])) / 2)
    return round(area, 2)
def mostrarPunto(punto):
    print ("Punto: (" + str(punto[0]) + ", " + str(punto[1]) + ")")
print ("Sistema de coordenadas")
print ("-------------------")
print ("Ingrese los 3 puntos del triangulo")
print ("-------------------")
x1 = float(input("Ingrese x del punto 1: "))
y1 = float(input("Ingrese y del punto 1: "))
punto1 = crearPunto(x1, y1)
x2 = float(input("Ingrese x del punto 2: "))
y2 = float(input("Ingrese y del punto 2: "))
punto2 = crearPunto(x2, y2)
x3 = float(input("Ingrese x del punto 3: "))
y3 = float(input("Ingrese y del punto 3: "))
punto3 = crearPunto(x3, y3)
print ("-------------------")
print ("Puntos ingresados:")
mostrarPunto(punto1)
mostrarPunto(punto2)
mostrarPunto(punto3)
print ("-------------------")
print ("Distancia entre punto 1 y 2:", distanciaEntrePuntos(punto1, punto2))
print ("Distancia entre punto 2 y 3:", distanciaEntrePuntos(punto2, punto3))
print ("Distancia entre punto 1 y 3:", distanciaEntrePuntos(punto1, punto3))
area = areaTriangulo(punto1, punto2, punto3)
print ("-------------------")
print ("El area del triangulo es:", area)
print ("-------------------")