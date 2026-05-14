""" Sistema de inventario de tienda
Crea un sistema que maneje el inventario de una tienda con las siguientes funciones:
Agregar productos, nombre y cantidad.
Buscar productos.
Actualizar cantidades.
Mostrar inventario completo.
Mostrar productos con stock bajo, menos de 5 unidades. """
productos = []
cantidades = []
def agregarProducto(nombre, cantidad):
    productos.append(nombre)
    cantidades.append(cantidad)
    print ("Producto agregado correctamente")
def buscarProducto(nombre):
    if nombre in productos:
        posicion = productos.index(nombre)
        print ("Producto:", productos[posicion], "- Cantidad:", cantidades[posicion])
    else:
        print ("Producto no encontrado")
def actualizarCantidad(nombre, nuevaCantidad):
    if nombre in productos:
        posicion = productos.index(nombre)
        cantidades[posicion] = nuevaCantidad
        print ("Cantidad actualizada")
    else:
        print ("Producto no encontrado")
def mostrarInventario():
    print ("-------------------")
    print ("Inventario completo")
    for i in range(len(productos)):
        print (productos[i], "-", cantidades[i], "unidades")
    print ("-------------------")
def stockBajo():
    print ("Productos con stock bajo (menos de 5):")
    encontrado = False
    for i in range(len(productos)):
        if cantidades[i] < 5:
            print (productos[i], "-", cantidades[i], "unidades")
            encontrado = True
    if encontrado == False:
        print ("No hay productos con stock bajo")
print ("Sistema de inventario")
print ("-------------------")
print ("1. Agregar producto")
print ("2. Buscar producto")
print ("3. Actualizar cantidad")
print ("4. Mostrar inventario")
print ("5. Stock bajo")
print ("6. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-6): "))
while option != "6":
    if option == "1":
        nombre = str(input("Ingrese el nombre del producto: "))
        cantidad = int(input("Ingrese la cantidad: "))
        agregarProducto(nombre, cantidad)
    elif option == "2":
        nombre = str(input("Ingrese el nombre del producto a buscar: "))
        buscarProducto(nombre)
    elif option == "3":
        nombre = str(input("Ingrese el nombre del producto a actualizar: "))
        nuevaCantidad = int(input("Ingrese la nueva cantidad: "))
        actualizarCantidad(nombre, nuevaCantidad)
    elif option == "4":
        mostrarInventario()
    elif option == "5":
        stockBajo()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-6): "))
print ("Adios")