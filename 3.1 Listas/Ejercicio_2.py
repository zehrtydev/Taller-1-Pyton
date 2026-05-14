""" Calculadora de estadísticas avanzada
Programa que reciba una lista de números y calcule:
Promedio, mediana y moda.
Números mayores y menores al promedio.
Rango, diferencia entre máximo y mínimo.
Frecuencia de cada número. """
numeros = []
cantidadNumeros = int(input("Cuantos numeros desea ingresar: "))
for i in range(cantidadNumeros):
    numero = float(input("Ingrese el numero " + str(i+1) + ": "))
    numeros.append(numero)
promedio = round(sum(numeros) / len(numeros), 2)
print ("El promedio es:", promedio)
numerosOrdenados = sorted(numeros)
mitad = len(numerosOrdenados) // 2
if len(numerosOrdenados) % 2 == 0:
    mediana = round((numerosOrdenados[mitad - 1] + numerosOrdenados[mitad]) / 2, 2)
else:
    mediana = numerosOrdenados[mitad]
print ("La mediana es:", mediana)
frecuencias = {}
for n in numeros:
    if n in frecuencias:
        frecuencias[n] += 1
    else:
        frecuencias[n] = 1
maxFrecuencia = max(frecuencias.values())
moda = []
for n in frecuencias:
    if frecuencias[n] == maxFrecuencia:
        moda.append(n)
print ("La moda es:", moda)
mayores = []
menores = []
for n in numeros:
    if n > promedio:
        mayores.append(n)
    elif n < promedio:
        menores.append(n)
print ("Numeros mayores al promedio:", mayores)
print ("Numeros menores al promedio:", menores)
rango = max(numeros) - min(numeros)
print ("El rango es:", round(rango, 2))
print ("-------------------")
print ("Frecuencia de cada numero:")
for n in frecuencias:
    print (n, "aparece", frecuencias[n], "veces")
print ("-------------------")