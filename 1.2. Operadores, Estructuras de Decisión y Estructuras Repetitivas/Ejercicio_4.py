""" Validador de contraseña
Crea un programa que pida una contraseña hasta que el usuario ingrese "python123" . Cuenta
los intentos realizados. """

print ("Validador de contraseña")
contraseña = "python123"
intentos = 0
while intentos < 3:
    ingreso = input("Ingrese su contraseña:")
    if ingreso == contraseña:
        print ("Contraseña correcta")
        break
    else:
        print("Contraseña Incorrecta")
        intentos+=1
        print ("Intentos restantes:" , 3-intentos)
        if intentos == 3:
            print("Has agotado tus intentos")

print (calcularRadio())