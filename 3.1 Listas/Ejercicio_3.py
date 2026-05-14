""" Juego de adivinanza de listas
Crea un juego donde:
El programa genere una lista secreta de 5 números, del 1 al 10.
El jugador debe adivinar la secuencia.
Mostrar pistas: cuántos números están en posición correcta.
Llevar registro de intentos. """
import random
listaSecreta = []
for i in range(5):
    listaSecreta.append(random.randint(1, 10))
intentos = 0
adivinado = False
print ("Juego de adivinanza de listas")
print ("Adivina la secuencia de 5 numeros del 1 al 10")
print ("-------------------")
while adivinado == False:
    intentos += 1
    print ("Intento numero:", intentos)
    listaJugador = []
    for i in range(5):
        numero = int(input("Ingrese el numero " + str(i+1) + ": "))
        listaJugador.append(numero)
    correctos = 0
    for i in range(5):
        if listaJugador[i] == listaSecreta[i]:
            correctos += 1
    print ("Numeros en posicion correcta:", correctos, "de 5")
    if correctos == 5:
        adivinado = True
        print ("Felicidades, adivinaste la secuencia!")
        print ("Lo lograste en", intentos, "intentos")
    else:
        print ("Sigue intentando...")
    print ("-------------------")
print ("La secuencia era:", listaSecreta)