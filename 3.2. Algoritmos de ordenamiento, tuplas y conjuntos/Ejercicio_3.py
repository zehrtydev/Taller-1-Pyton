""" Análisis de datos académicos
Usar conjuntos para analizar datos de estudiantes: materias en común, estudiantes únicos por
carrera, entre otros. """
ingenieria = {"Juan", "Maria", "Pedro", "Ana", "Carlos"}
medicina = {"Maria", "Luis", "Ana", "Sofia", "Diego"}
derecho = {"Pedro", "Sofia", "Jorge", "Ana", "Lucia"}
materiasIngenieria = {"Matematicas", "Fisica", "Programacion", "Quimica"}
materiasMedicina = {"Biologia", "Quimica", "Anatomia", "Fisica"}
materiasDerecho = {"Derecho Civil", "Constitucion", "Etica", "Logica"}
print ("Analisis de datos academicos")
print ("-------------------")
comunIngMed = ingenieria & medicina
print ("Estudiantes en comun entre Ingenieria y Medicina:", comunIngMed)
comunIngDer = ingenieria & derecho
print ("Estudiantes en comun entre Ingenieria y Derecho:", comunIngDer)
comunMedDer = medicina & derecho
print ("Estudiantes en comun entre Medicina y Derecho:", comunMedDer)
print ("-------------------")
todosEstudiantes = ingenieria | medicina | derecho
print ("Total de estudiantes unicos:", len(todosEstudiantes))
print ("Estudiantes:", todosEstudiantes)
print ("-------------------")
soloIngenieria = ingenieria - medicina - derecho
print ("Solo en Ingenieria:", soloIngenieria)
soloMedicina = medicina - ingenieria - derecho
print ("Solo en Medicina:", soloMedicina)
soloDerecho = derecho - ingenieria - medicina
print ("Solo en Derecho:", soloDerecho)
print ("-------------------")
materiasComun = materiasIngenieria & materiasMedicina
print ("Materias en comun entre Ingenieria y Medicina:", materiasComun)
todasMaterias = materiasIngenieria | materiasMedicina | materiasDerecho
print ("Total de materias unicas:", len(todasMaterias))
print ("-------------------")