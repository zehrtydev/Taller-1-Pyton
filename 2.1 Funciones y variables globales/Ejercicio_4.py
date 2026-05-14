""" Conversor de unidades
Crea funciones para convertir:
Metros a centímetros y kilómetros.
Kilos a gramos y libras.
Horas a minutos y segundos.
Incluye un menú principal que permita elegir el tipo de conversión. """
def metrosACentimetros(metros):
    return round(metros * 100, 2)
def metrosAKilometros(metros):
    return round(metros / 1000, 2)
def kilosAGramos(kilos):
    return round(kilos * 1000, 2)
def kilosALibras(kilos):
    return round(kilos * 2.20462, 2)
def horasAMinutos(horas):
    return round(horas * 60, 2)
def horasASegundos(horas):
    return round(horas * 3600, 2)
print ("Conversor de unidades")
print ("-------------------")
print ("1) Metros a centimetros y kilometros")
print ("2) Kilos a gramos y libras")
print ("3) Horas a minutos y segundos")
print ("4) Salir")
print ("-------------------")
option = (input("Seleccione la opcion (1-4): "))
while option != "4":
    if option == "1":
        metros = float(input("Ingrese los metros a convertir: "))
        print (metros, "metros equivalen a", metrosACentimetros(metros), "centimetros")
        print (metros, "metros equivalen a", metrosAKilometros(metros), "kilometros")
    elif option == "2":
        kilos = float(input("Ingrese los kilos a convertir: "))
        print (kilos, "kilos equivalen a", kilosAGramos(kilos), "gramos")
        print (kilos, "kilos equivalen a", kilosALibras(kilos), "libras")
    elif option == "3":
        horas = float(input("Ingrese las horas a convertir: "))
        print (horas, "horas equivalen a", horasAMinutos(horas), "minutos")
        print (horas, "horas equivalen a", horasASegundos(horas), "segundos")
    else:
        print ("Opcion no valida")
    print ("-------------------")
    option = (input("Seleccione la opcion (1-4): "))
print ("Adios")