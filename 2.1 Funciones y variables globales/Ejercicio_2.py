""" """ """ Sistema de notas estudiantil
Crea un programa con las siguientes funciones:
agregar_nota(nota) : agrega una nota a un total global.
calcular_promedio() : calcula el promedio de todas las notas.
contar_notas() : cuenta cuántas notas se han ingresado.
reset_notas() : reinicia el sistema.
mostrar_estado() : muestra el resumen completo.
idEstudiante = float(input("Ingrese el identificador del estudiante: "))
nombreEstudiante = str(input("Ingrese el nombre del estudiante: "))
carreraEstudiante = str(input("Ingrese la carrera del estudiante: "))"""
notasEstudiantes = []
limiteNotas = 0
def agregarNota(nota):
    global notasEstudiantes
    notasEstudiantes.append(nota)
    print("Nota agregada")
def contarNotas():
    print("Cantidad de notas:", len(notasEstudiantes))
def calcularPromedio():
    if len(notasEstudiantes) == 0:
        print("No hay notas")
    else:
        print("Promedio:", round(sum(notasEstudiantes)/len(notasEstudiantes), 2))
def resetNotas():
    notasEstudiantes.clear()
    print("Notas reiniciadas")
def mostrarEstado():
    print("Notas del estudiante: ", notasEstudiantes)
    print("Cantidad de notas: ", len(notasEstudiantes))
    if len(notasEstudiantes) > 0:
        print("Promedio de notas: ", round(sum(notasEstudiantes)/len(notasEstudiantes), 2))
    else:
        print("No hay notas registradas")
print ("Sistema de notas")
print ("-------------------")
print ("1. Agregar nota")
print ("2. Calcular promedio")
print ("3. Contar notas")
print ("4. Reiniciar notas")
print ("5. Mostrar estado")
print ("6. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-6): "))
while option != "6":
    if option == "1":
        limiteNotas = int(input("Ingrese la cantidad de notas que desea agregar: "))
        for i in range(limiteNotas):
            agregarNota(float(input("Ingrese la nota a agregar: ")))
        option = input("Ingrese su opcion (1-6): ")
    elif option == "2":
        calcularPromedio()
        option = input("Ingrese su opcion (1-6): ")
    elif option == "3":
        contarNotas()
        option = input("Ingrese su opcion (1-6): ")
    elif option == "4":
        resetNotas()
        option = input("Ingrese su opcion (1-6): ")
    elif option == "5":
        mostrarEstado()
        option = input("Ingrese su opcion (1-6): ")
    elif option == "6":
        print("Adios")
        break
    else:
        print("Opcion no valida, intentelo nuevamente")
        option = input("Ingrese su opcion (1-6): ")
print("Adios")