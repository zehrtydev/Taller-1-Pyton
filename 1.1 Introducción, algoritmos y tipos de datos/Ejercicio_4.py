""" Manipulación de texto
Solicitar una frase al usuario y mostrar:
La frase en mayúsculas
La frase en minúsculas
El número de palabras en la frase
La primera palabra de la frase
La última palabra de la frase """

print("Manipulación de texto")
frase = str(input("Ingrese una frase: "))
frase_mayusculas = frase.upper()
frase_minusculas = frase.lower()
palabras= frase.split()
numeroPalabras = len(palabras)
primera = palabras[0]
ultima = palabras[-1]
print (frase_mayusculas)
print (frase_minusculas)
print (numeroPalabras)
print (primera)
print (ultima)

