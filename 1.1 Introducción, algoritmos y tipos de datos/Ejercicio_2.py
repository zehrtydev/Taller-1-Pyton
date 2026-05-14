""" Tienda virtual básica
Crear un programa que simule una compra en una tienda.
Requisitos:
Solicitar el nombre del producto
Solicitar el precio unitario
Solicitar la cantidad a comprar
Calcular el subtotal
Calcular el IVA (19%)
Mostrar el total a pagar. """

print ("Tienda Otaku")
nombreArticulo = str(input("Ingrese el nombre de su articulo: "))
precioArticulo = float(input("Ingrese el precio de su articulo: "))
cantidadArticulo = float(input("Ingrese la cantidad de su articulo: "))
IVA = 1.19
subTotal = precioArticulo * cantidadArticulo
total = subTotal * IVA
print ("El total de su compra es: ", total)