""" Organizador de estudiantes y calificaciones
Sistema que maneje:
Lista de estudiantes con sus calificaciones.
Agregar y eliminar estudiantes.
Calcular promedio por estudiante y del grupo.
Encontrar el mejor y peor estudiante.
Generar reporte completo. """
estudiantes = []
calificaciones = []
def agregarEstudiante(nombre, notas):
    estudiantes.append(nombre)
    calificaciones.append(notas)
    print ("Estudiante agregado")
def eliminarEstudiante(nombre):
    if nombre in estudiantes:
        posicion = estudiantes.index(nombre)
        estudiantes.pop(posicion)
        calificaciones.pop(posicion)
        print ("Estudiante eliminado")
    else:
        print ("Estudiante no encontrado")
def promedioEstudiante(nombre):
    if nombre in estudiantes:
        posicion = estudiantes.index(nombre)
        prom = round(sum(calificaciones[posicion]) / len(calificaciones[posicion]), 2)
        print ("Promedio de", nombre, ":", prom)
    else:
        print ("Estudiante no encontrado")
def promedioGrupo():
    if len(estudiantes) == 0:
        print ("No hay estudiantes")
    else:
        totalNotas = 0
        cantidadNotas = 0
        for notas in calificaciones:
            totalNotas += sum(notas)
            cantidadNotas += len(notas)
        print ("Promedio del grupo:", round(totalNotas / cantidadNotas, 2))
def mejorEstudiante():
    if len(estudiantes) == 0:
        print ("No hay estudiantes")
    else:
        promedios = []
        for notas in calificaciones:
            promedios.append(round(sum(notas) / len(notas), 2))
        mejor = promedios.index(max(promedios))
        print ("Mejor estudiante:", estudiantes[mejor], "con promedio de", max(promedios))
def peorEstudiante():
    if len(estudiantes) == 0:
        print ("No hay estudiantes")
    else:
        promedios = []
        for notas in calificaciones:
            promedios.append(round(sum(notas) / len(notas), 2))
        peor = promedios.index(min(promedios))
        print ("Peor estudiante:", estudiantes[peor], "con promedio de", min(promedios))
def reporteCompleto():
    print ("-------------------")
    print ("Reporte completo")
    for i in range(len(estudiantes)):
        prom = round(sum(calificaciones[i]) / len(calificaciones[i]), 2)
        print (estudiantes[i], "- Notas:", calificaciones[i], "- Promedio:", prom)
    promedioGrupo()
    mejorEstudiante()
    peorEstudiante()
    print ("-------------------")
print ("Organizador de estudiantes")
print ("-------------------")
print ("1. Agregar estudiante")
print ("2. Eliminar estudiante")
print ("3. Promedio de estudiante")
print ("4. Promedio del grupo")
print ("5. Mejor estudiante")
print ("6. Peor estudiante")
print ("7. Reporte completo")
print ("8. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-8): "))
while option != "8":
    if option == "1":
        nombre = str(input("Ingrese el nombre del estudiante: "))
        cantNotas = int(input("Cuantas notas tiene: "))
        notas = []
        for i in range(cantNotas):
            nota = float(input("Ingrese la nota " + str(i+1) + ": "))
            notas.append(nota)
        agregarEstudiante(nombre, notas)
    elif option == "2":
        nombre = str(input("Ingrese el nombre a eliminar: "))
        eliminarEstudiante(nombre)
    elif option == "3":
        nombre = str(input("Ingrese el nombre del estudiante: "))
        promedioEstudiante(nombre)
    elif option == "4":
        promedioGrupo()
    elif option == "5":
        mejorEstudiante()
    elif option == "6":
        peorEstudiante()
    elif option == "7":
        reporteCompleto()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-8): "))
print ("Adios")