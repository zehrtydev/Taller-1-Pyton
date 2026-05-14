""" Sistema de inventario simple
Crea un sistema que maneje un inventario con variable global productos_disponibles = 100 :
vender_producto(cantidad) : reduce el inventario.
reabastecer(cantidad) : aumenta el inventario.
consultar_inventario() : muestra la cantidad disponible.
inventario_bajo() : retorna True si hay menos de 10 productos.
reporte_inventario() : muestra un reporte completo. """
productos_disponibles = 100
def venderProducto(cantidad):
    global productos_disponibles
    if cantidad > productos_disponibles:
        print ("No hay suficientes productos para vender")
    else:
        productos_disponibles -= cantidad
        print ("Se vendieron", round(cantidad), "productos")
def reabastecer(cantidad):
    global productos_disponibles
    productos_disponibles += cantidad
    print ("Se reabastecieron", round(cantidad), "productos")
def consultarInventario():
    print ("Productos disponibles:", productos_disponibles)
def inventarioBajo():
    if productos_disponibles < 10:
        print ("Alerta: inventario bajo!")
        return True
    else:
        print ("El inventario esta bien")
        return False
def reporteInventario():
    print ("-------------------")
    print ("Reporte de inventario")
    print ("Productos disponibles:", productos_disponibles)
    inventarioBajo()
    print ("-------------------")
print ("Sistema de inventario")
print ("-------------------")
print ("1. Vender producto")
print ("2. Reabastecer")
print ("3. Consultar inventario")
print ("4. Verificar inventario bajo")
print ("5. Reporte completo")
print ("6. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-6): "))
while option != "6":
    if option == "1":
        cantidad = float(input("Ingrese la cantidad a vender: "))
        venderProducto(cantidad)
    elif option == "2":
        cantidad = float(input("Ingrese la cantidad a reabastecer: "))
        reabastecer(cantidad)
    elif option == "3":
        consultarInventario()
    elif option == "4":
        inventarioBajo()
    elif option == "5":
        reporteInventario()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-6): "))
print ("Adios")