""" Clasificador de edades
Escribe un programa que pida la edad de una persona y clasifique según:
0-12: Niño
13-17: Adolescente
18-64: Adulto
65+: Adulto mayor """

print ("Clasificador de edades")
edad = float(input("Ingrese su edad en numero:"))
if edad<12:
    print ("Usted en un niño, su edad es:",round(edad))
elif edad>13 and edad<17:
    print ("Usted en un adolecente, su edad es:",round(edad))
elif edad>18 and edad<64:
    print ("Usted en un adulto, su edad es:",round(edad))
elif edad>65:
    print ("Usted en un aduloto mayor, su edad es:",round(edad))