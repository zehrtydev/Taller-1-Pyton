""" Comparador de algoritmos
Crear un programa que implemente los tres algoritmos de ordenamiento vistos y compare su
eficiencia con listas de diferentes tamaños. """
import time
import random
def burbujaSort(lista):
    listaCopiada = lista.copy()
    n = len(listaCopiada)
    for i in range(n):
        for j in range(0, n-i-1):
            if listaCopiada[j] > listaCopiada[j+1]:
                listaCopiada[j], listaCopiada[j+1] = listaCopiada[j+1], listaCopiada[j]
    return listaCopiada
def seleccionSort(lista):
    listaCopiada = lista.copy()
    n = len(listaCopiada)
    for i in range(n):
        minimo = i
        for j in range(i+1, n):
            if listaCopiada[j] < listaCopiada[minimo]:
                minimo = j
        listaCopiada[i], listaCopiada[minimo] = listaCopiada[minimo], listaCopiada[i]
    return listaCopiada
def insercionSort(lista):
    listaCopiada = lista.copy()
    for i in range(1, len(listaCopiada)):
        actual = listaCopiada[i]
        j = i - 1
        while j >= 0 and actual < listaCopiada[j]:
            listaCopiada[j+1] = listaCopiada[j]
            j -= 1
        listaCopiada[j+1] = actual
    return listaCopiada
print ("Comparador de algoritmos de ordenamiento")
print ("-------------------")
tamaños = [100, 500, 1000, 2000]
for tamaño in tamaños:
    lista = []
    for i in range(tamaño):
        lista.append(random.randint(1, 10000))
    print ("Tamaño de lista:", tamaño)
    inicio = time.time()
    burbujaSort(lista)
    fin = time.time()
    print ("Burbuja:", round(fin - inicio, 4), "segundos")
    inicio = time.time()
    seleccionSort(lista)
    fin = time.time()
    print ("Seleccion:", round(fin - inicio, 4), "segundos")
    inicio = time.time()
    insercionSort(lista)
    fin = time.time()
    print ("Insercion:", round(fin - inicio, 4), "segundos")
    print ("-------------------")
print ("Comparacion finalizada")