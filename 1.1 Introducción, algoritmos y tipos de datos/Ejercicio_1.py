""" Calculadora de IMC
Crea un programa que calcule el Índice de Masa Corporal (IMC).
Fórmula: IMC = peso / (altura2)
Requisitos:
Solicitar peso en kilogramos
Solicitar altura en metros
Calcular y mostrar el IMC con 2 decimales
Mostrar un mensaje según el resultado:
IMC < 18.5: "Bajo peso"
IMC 18.5-24.9: "Peso normal"
IMC 25-29.9: "Sobrepeso"
IMC ≥ 30: "Obesidad". """

print ("Calculadora de IMC")
peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en m: "))
IMC=(peso/altura**2)
IMC=round(IMC,2)
if IMC<18.5:
    print ("Esta bajito de peso, su IMC es:", IMC)
elif IMC>=18.5:
    print ("Usted esta en su peso normal, su IMC es:", IMC)
elif IMC>=25:
    print ("Usted esta pasado de peso, su IMC es:", IMC)
elif IMC>=30:
    print ("Usted esta en obesidad, su IMC es:", IMC)