""" Analizador de encuestas
Programa que procese encuestas y genere:
Estadísticas por pregunta.
Respuestas más comunes.
Porcentajes de cada opción.
Reporte final. """
encuesta = {}
def agregarPregunta(pregunta, opciones):
    encuesta[pregunta] = {"opciones": opciones, "respuestas": []}
    print ("Pregunta agregada")
def responderEncuesta():
    for pregunta in encuesta:
        print ("-------------------")
        print (pregunta)
        opciones = encuesta[pregunta]["opciones"]
        for i in range(len(opciones)):
            print (str(i+1) + ")", opciones[i])
        respuesta = int(input("Ingrese su respuesta (1-" + str(len(opciones)) + "): "))
        if respuesta >= 1 and respuesta <= len(opciones):
            encuesta[pregunta]["respuestas"].append(opciones[respuesta-1])
            print ("Respuesta registrada")
        else:
            print ("Opcion no valida")
def estadisticasPorPregunta():
    print ("-------------------")
    print ("Estadisticas por pregunta")
    for pregunta in encuesta:
        print ("-------------------")
        print ("Pregunta:", pregunta)
        respuestas = encuesta[pregunta]["respuestas"]
        if len(respuestas) == 0:
            print ("No hay respuestas")
        else:
            frecuencia = {}
            for r in respuestas:
                if r in frecuencia:
                    frecuencia[r] += 1
                else:
                    frecuencia[r] = 1
            for opcion in frecuencia:
                porcentaje = round((frecuencia[opcion] / len(respuestas)) * 100, 2)
                print (opcion, ":", frecuencia[opcion], "respuestas (", porcentaje, "%)")
            masComun = max(frecuencia, key=frecuencia.get)
            print ("Respuesta mas comun:", masComun)
    print ("-------------------")
def reporteFinal():
    print ("-------------------")
    print ("Reporte final de la encuesta")
    totalPreguntas = len(encuesta)
    print ("Total de preguntas:", totalPreguntas)
    for pregunta in encuesta:
        print ("-------------------")
        print ("Pregunta:", pregunta)
        print ("Total de respuestas:", len(encuesta[pregunta]["respuestas"]))
        respuestas = encuesta[pregunta]["respuestas"]
        if len(respuestas) > 0:
            frecuencia = {}
            for r in respuestas:
                if r in frecuencia:
                    frecuencia[r] += 1
                else:
                    frecuencia[r] = 1
            for opcion in frecuencia:
                porcentaje = round((frecuencia[opcion] / len(respuestas)) * 100, 2)
                print (opcion, ":", porcentaje, "%")
    print ("-------------------")
    print ("Fin del reporte")
print ("Analizador de encuestas")
print ("-------------------")
print ("1. Agregar pregunta")
print ("2. Responder encuesta")
print ("3. Estadisticas por pregunta")
print ("4. Reporte final")
print ("5. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-5): "))
while option != "5":
    if option == "1":
        pregunta = str(input("Ingrese la pregunta: "))
        cantOpciones = int(input("Cuantas opciones tiene: "))
        opciones = []
        for i in range(cantOpciones):
            opcion = str(input("Ingrese la opcion " + str(i+1) + ": "))
            opciones.append(opcion)
        agregarPregunta(pregunta, opciones)
    elif option == "2":
        if len(encuesta) == 0:
            print ("No hay preguntas agregadas")
        else:
            responderEncuesta()
    elif option == "3":
        estadisticasPorPregunta()
    elif option == "4":
        reporteFinal()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-5): "))
print ("Adios")