""" Sistema de gestión estudiantil
Crear un sistema que maneje estudiantes con:
Datos personales: nombre, edad, carrera.
Calificaciones por materia.
Cálculo de promedio general.
Búsqueda por carrera.
Reporte completo. """
estudiantes = {}
def agregarEstudiante(identificador, nombre, edad, carrera, calificaciones):
    estudiantes[identificador] = {
        "nombre": nombre,
        "edad": edad,
        "carrera": carrera,
        "calificaciones": calificaciones
    }
    print ("Estudiante agregado correctamente")
def calcularPromedio(identificador):
    if identificador in estudiantes:
        notas = estudiantes[identificador]["calificaciones"]
        if len(notas) == 0:
            print ("No tiene calificaciones")
        else:
            totalNotas = 0
            for materia in notas:
                totalNotas += notas[materia]
            promedio = round(totalNotas / len(notas), 2)
            print ("Promedio de", estudiantes[identificador]["nombre"], ":", promedio)
    else:
        print ("Estudiante no encontrado")
def buscarPorCarrera(carrera):
    encontrado = False
    for est in estudiantes:
        if estudiantes[est]["carrera"].lower() == carrera.lower():
            print ("ID:", est, "- Nombre:", estudiantes[est]["nombre"], "- Edad:", estudiantes[est]["edad"])
            encontrado = True
    if encontrado == False:
        print ("No se encontraron estudiantes en esa carrera")
def reporteCompleto():
    print ("-------------------")
    print ("Reporte completo de estudiantes")
    for est in estudiantes:
        datos = estudiantes[est]
        print ("ID:", est)
        print ("Nombre:", datos["nombre"])
        print ("Edad:", datos["edad"])
        print ("Carrera:", datos["carrera"])
        print ("Calificaciones:", datos["calificaciones"])
        notas = datos["calificaciones"]
        if len(notas) > 0:
            totalNotas = 0
            for materia in notas:
                totalNotas += notas[materia]
            print ("Promedio:", round(totalNotas / len(notas), 2))
        print ("-------------------")
print ("Sistema de gestion estudiantil")
print ("-------------------")
print ("1. Agregar estudiante")
print ("2. Calcular promedio")
print ("3. Buscar por carrera")
print ("4. Reporte completo")
print ("5. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-5): "))
while option != "5":
    if option == "1":
        identificador = str(input("Ingrese el ID del estudiante: "))
        nombre = str(input("Ingrese el nombre: "))
        edad = int(input("Ingrese la edad: "))
        carrera = str(input("Ingrese la carrera: "))
        cantMaterias = int(input("Cuantas materias tiene: "))
        calificaciones = {}
        for i in range(cantMaterias):
            materia = str(input("Ingrese el nombre de la materia: "))
            nota = float(input("Ingrese la nota de " + materia + ": "))
            calificaciones[materia] = nota
        agregarEstudiante(identificador, nombre, edad, carrera, calificaciones)
    elif option == "2":
        identificador = str(input("Ingrese el ID del estudiante: "))
        calcularPromedio(identificador)
    elif option == "3":
        carrera = str(input("Ingrese la carrera a buscar: "))
        buscarPorCarrera(carrera)
    elif option == "4":
        reporteCompleto()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-5): "))
print ("Adios")