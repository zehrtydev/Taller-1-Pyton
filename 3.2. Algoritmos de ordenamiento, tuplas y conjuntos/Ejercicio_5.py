""" Procesador de texto
Usar conjuntos para encontrar palabras únicas en un texto y tuplas para almacenar estadísticas. """
print ("Procesador de texto")
print ("-------------------")
texto = str(input("Ingrese un texto: "))
palabras = texto.split()
palabrasMinusculas = []
for p in palabras:
    palabrasMinusculas.append(p.lower())
palabrasUnicas = set(palabrasMinusculas)
print ("Palabras unicas encontradas:", palabrasUnicas)
print ("Cantidad de palabras unicas:", len(palabrasUnicas))
frecuencias = {}
for p in palabrasMinusculas:
    if p in frecuencias:
        frecuencias[p] += 1
    else:
        frecuencias[p] = 1
print ("-------------------")
print ("Frecuencia de cada palabra:")
for palabra in frecuencias:
    print (palabra, ":", frecuencias[palabra], "veces")
totalPalabras = len(palabras)
totalUnicas = len(palabrasUnicas)
totalCaracteres = len(texto)
palabraMasLarga = max(palabrasMinusculas, key=len)
estadisticas = (totalPalabras, totalUnicas, totalCaracteres, palabraMasLarga)
print ("-------------------")
print ("Estadisticas del texto:")
print ("Total de palabras:", estadisticas[0])
print ("Palabras unicas:", estadisticas[1])
print ("Total de caracteres:", estadisticas[2])
print ("Palabra mas larga:", estadisticas[3])
print ("-------------------")