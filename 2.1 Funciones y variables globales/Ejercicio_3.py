""" Juego de adivinanza mejorado
Crea un juego donde:
Una función genere un número aleatorio entre 1 y 100. Puedes usar numero = 50 .
Una función verifique si la adivinanza es correcta, mayor o menor.
Una función lleve el conteo de intentos usando variable global.
Una función muestre las estadísticas finales. """
import random
intentos = 0
numeroSecreto = random.randint(1, 100)
def verificarAdivinanza(intento):
    global intentos
    intentos += 1
    if intento == numeroSecreto:
        print ("Felicidades, adivinaste el numero!")
        return True
    elif intento > numeroSecreto:
        print ("El numero es menor, intenta de nuevo")
        return False
    else:
        print ("El numero es mayor, intenta de nuevo")
        return False
def contarIntentos():
    print ("Llevas", intentos, "intentos")
def mostrarEstadisticas():
    print ("-------------------")
    print ("Estadisticas finales")
    print ("El numero secreto era:", numeroSecreto)
    print ("Total de intentos:", intentos)
    if intentos <= 5:
        print ("Excelente, eres muy bueno!")
    elif intentos <= 10:
        print ("Nada mal, sigue practicando")
    else:
        print ("Puedes mejorar, sigue intentando")
    print ("-------------------")
print ("Juego de adivinanza")
print ("Adivina el numero entre 1 y 100")
print ("-------------------")
adivinado = False
while adivinado == False:
    intento = int(input("Ingrese su numero: "))
    adivinado = verificarAdivinanza(intento)
    if adivinado == False:
        contarIntentos()
mostrarEstadisticas()