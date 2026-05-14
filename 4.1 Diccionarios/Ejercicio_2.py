""" Tienda virtual
Sistema de e-commerce con:
Catálogo de productos: nombre, precio, categoría, stock.
Carrito de compras.
Cálculo de total con descuentos.
Gestión de inventario. """
catalogo = {}
carrito = {}
def agregarProducto(nombre, precio, categoria, stock):
    catalogo[nombre] = {
        "precio": precio,
        "categoria": categoria,
        "stock": stock
    }
    print ("Producto agregado al catalogo")
def mostrarCatalogo():
    print ("-------------------")
    print ("Catalogo de productos")
    for producto in catalogo:
        datos = catalogo[producto]
        print (producto, "- Precio:", datos["precio"], "- Categoria:", datos["categoria"], "- Stock:", datos["stock"])
    print ("-------------------")
def agregarAlCarrito(nombre, cantidad):
    if nombre in catalogo:
        if catalogo[nombre]["stock"] >= cantidad:
            if nombre in carrito:
                carrito[nombre] += cantidad
            else:
                carrito[nombre] = cantidad
            catalogo[nombre]["stock"] -= cantidad
            print (nombre, "agregado al carrito")
        else:
            print ("No hay suficiente stock")
    else:
        print ("Producto no encontrado en el catalogo")
def verCarrito():
    print ("-------------------")
    print ("Carrito de compras")
    total = 0
    for producto in carrito:
        subtotal = catalogo[producto]["precio"] * carrito[producto]
        total += subtotal
        print (producto, "- Cantidad:", carrito[producto], "- Subtotal:", round(subtotal, 2))
    print ("-------------------")
    if total > 100000:
        descuento = total * 0.10
        print ("Descuento del 10%:", round(descuento, 2))
        total = total - descuento
    elif total > 50000:
        descuento = total * 0.05
        print ("Descuento del 5%:", round(descuento, 2))
        total = total - descuento
    print ("Total a pagar:", round(total, 2))
    print ("-------------------")
def gestionInventario():
    print ("-------------------")
    print ("Estado del inventario")
    for producto in catalogo:
        stock = catalogo[producto]["stock"]
        estado = "OK"
        if stock < 5:
            estado = "BAJO"
        print (producto, "- Stock:", stock, "-", estado)
    print ("-------------------")
print ("Tienda Virtual")
print ("-------------------")
print ("1. Agregar producto al catalogo")
print ("2. Mostrar catalogo")
print ("3. Agregar al carrito")
print ("4. Ver carrito")
print ("5. Gestion de inventario")
print ("6. Salir")
print ("-------------------")
option = (input("Ingrese su opcion (1-6): "))
while option != "6":
    if option == "1":
        nombre = str(input("Ingrese el nombre del producto: "))
        precio = float(input("Ingrese el precio: "))
        categoria = str(input("Ingrese la categoria: "))
        stock = int(input("Ingrese el stock: "))
        agregarProducto(nombre, precio, categoria, stock)
    elif option == "2":
        mostrarCatalogo()
    elif option == "3":
        nombre = str(input("Ingrese el nombre del producto: "))
        cantidad = int(input("Ingrese la cantidad: "))
        agregarAlCarrito(nombre, cantidad)
    elif option == "4":
        verCarrito()
    elif option == "5":
        gestionInventario()
    else:
        print ("Opcion no valida")
    option = (input("Ingrese su opcion (1-6): "))
print ("Adios")