""" Simulador de playlist musical
Programa que simule una playlist con:
Agregar canciones, título, artista y duración.
Reproducir siguiente y anterior.
Modo aleatorio.
Buscar canciones.
Duración total de la playlist. """
import random
titulos = []
artistas = []
duraciones = []
cancionActual = 0
def agregarCancion(titulo, artista, duracion):
    titulos.append(titulo)
    artistas.append(artista)
    duraciones.append(duracion)
    print ("Cancion agregada a la playlist")
def reproducirSiguiente():
    global cancionActual
    if len(titulos) == 0:
        print ("La playlist esta vacia")
    else:
        cancionActual = (cancionActual + 1) % len(titulos)
        print ("Reproduciendo:", titulos[cancionActual], "-", artistas[cancionActual], "(", duraciones[cancionActual], "min)")
def reproducirAnterior():
    global cancionActual
    if len(titulos) == 0:
        print ("La playlist esta vacia")
    else:
        cancionActual = (cancionActual - 1) % len(titulos)
        print ("Reproduciendo:", titulos[cancionActual], "-", artistas[cancionActual], "(", duraciones[cancionActual], "min)")
def modoAleatorio():
    global cancionActual
    if len(titulos) == 0:
        print ("La playlist esta vacia")
    else:
        cancionActual = random.randint(0, len(titulos) - 1)
        print ("Reproduciendo aleatoriamente:", titulos[cancionActual], "-", artistas[cancionActual])
def buscarCancion(titulo):
    if titulo in titulos:
        posicion = titulos.index(titulo)
        print ("Cancion encontrada:", titulos[posicion], "-", artistas[posicion], "(", duraciones[posicion], "min)")
    else:
        print ("Cancion no encontrada")
def duracionTotal():
    total = sum(duraciones)
    print ("Duracion total de la playlist:", round(total, 2), "minutos")
print ("Simulador de Playlist")
print ("-------------------")
print ("1. Agregar cancion")
print ("2. Siguiente cancion")
print ("3. Anterior cancion")
print ("4. Modo aleatorio")
print ("5. Buscar cancion")
print ("6. Duracion total")
print ("7. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-7): "))
while option != "7":
    if option == "1":
        titulo = str(input("Ingrese el titulo de la cancion: "))
        artista = str(input("Ingrese el artista: "))
        duracion = float(input("Ingrese la duracion en minutos: "))
        agregarCancion(titulo, artista, duracion)
    elif option == "2":
        reproducirSiguiente()
    elif option == "3":
        reproducirAnterior()
    elif option == "4":
        modoAleatorio()
    elif option == "5":
        titulo = str(input("Ingrese el titulo a buscar: "))
        buscarCancion(titulo)
    elif option == "6":
        duracionTotal()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-7): "))
print ("Adios")