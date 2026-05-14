""" Gestor de biblioteca con tuplas
Crear un sistema que use tuplas para almacenar información de libros: título, autor, año y género.
Además, debe incluir funciones para buscar y organizar. """
libros = []
def agregarLibro(titulo, autor, año, genero):
    libro = (titulo, autor, año, genero)
    libros.append(libro)
    print ("Libro agregado correctamente")
def buscarPorTitulo(titulo):
    encontrado = False
    for libro in libros:
        if libro[0].lower() == titulo.lower():
            print ("Titulo:", libro[0], "- Autor:", libro[1], "- Año:", libro[2], "- Genero:", libro[3])
            encontrado = True
    if encontrado == False:
        print ("Libro no encontrado")
def buscarPorAutor(autor):
    encontrado = False
    for libro in libros:
        if libro[1].lower() == autor.lower():
            print ("Titulo:", libro[0], "- Autor:", libro[1], "- Año:", libro[2], "- Genero:", libro[3])
            encontrado = True
    if encontrado == False:
        print ("No se encontraron libros de ese autor")
def organizarPorAño():
    librosOrdenados = sorted(libros, key=lambda x: x[2])
    print ("Libros ordenados por año:")
    for libro in librosOrdenados:
        print ("Titulo:", libro[0], "- Autor:", libro[1], "- Año:", libro[2], "- Genero:", libro[3])
def mostrarTodos():
    print ("-------------------")
    print ("Todos los libros:")
    for libro in libros:
        print ("Titulo:", libro[0], "- Autor:", libro[1], "- Año:", libro[2], "- Genero:", libro[3])
    print ("Total de libros:", len(libros))
    print ("-------------------")
print ("Gestor de biblioteca")
print ("-------------------")
print ("1. Agregar libro")
print ("2. Buscar por titulo")
print ("3. Buscar por autor")
print ("4. Organizar por año")
print ("5. Mostrar todos")
print ("6. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-6): "))
while option != "6":
    if option == "1":
        titulo = str(input("Ingrese el titulo: "))
        autor = str(input("Ingrese el autor: "))
        año = int(input("Ingrese el año: "))
        genero = str(input("Ingrese el genero: "))
        agregarLibro(titulo, autor, año, genero)
    elif option == "2":
        titulo = str(input("Ingrese el titulo a buscar: "))
        buscarPorTitulo(titulo)
    elif option == "3":
        autor = str(input("Ingrese el autor a buscar: "))
        buscarPorAutor(autor)
    elif option == "4":
        organizarPorAño()
    elif option == "5":
        mostrarTodos()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-6): "))
print ("Adios")