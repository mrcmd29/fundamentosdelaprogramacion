#tarea.
#apartir del lunes 26 no hay mas clases presenciales

#Los comandos de bosh de linux

#Lista de compras

while True:
    print("1. Agregar producto")
    print("2. Ver lista de compras")
    print("3. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        producto = input("Ingrese el nombre del producto: ")
        with open("lista_compras.txt", "a") as file:
            file.write(producto + "\n")
        print(f"Producto '{producto}' agregado a la lista.")
        
    elif opcion == "2":
        try:
            with open("lista_compras.txt", "r") as file:
                productos = file.readlines()
                if productos:
                    print("Lista de compras:")
                    for p in productos:
                        print(f"- {p.strip()}")
                else:
                    print("La lista de compras está vacía.")
        except FileNotFoundError:
            print("La lista de compras no existe.")
            
    elif opcion == "3":
        print("Saliendo del programa.")
        break
        
    else:
        print("Opción no válida, intente nuevamente.")
# Fin del programa