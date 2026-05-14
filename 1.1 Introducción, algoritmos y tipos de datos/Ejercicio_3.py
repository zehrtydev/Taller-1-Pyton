""" Conversor de tiempo
Crear un programa que convierta minutos a horas y minutos.
Ejemplo:
Entrada: 135 minutos
Salida: "135 minutos equivalen a 2 horas y 15 minutos". """

print ("Conversor de tiempo")
minutos = float(input("Ingrese los minutos a convertir: "))
minutosRestantes = minutos % 60
horas = minutos // 60
minutos=round(minutos,)
minutosRestantes=round(minutosRestantes,)
horas=round(horas,)
print (minutos, "minutos equivalen a",horas,"horas y ",minutosRestantes, "minutos")