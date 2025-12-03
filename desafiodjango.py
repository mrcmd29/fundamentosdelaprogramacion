#Lista de compras

compras=[]
compras_precio={}

def agregar_producto(nombre, precio):
    if nombre in compras:
        print(f"El producto {nombre} ya está en la lista.")
    else:
        compras.append(nombre)
        compras_precio[nombre] = precio
        print(f"Producto {nombre} agregado con un precio de {precio}.")