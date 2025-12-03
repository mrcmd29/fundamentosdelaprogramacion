#Los 2 primeros print son lo que se mostrará primero
print("============\nCalculadora\n============\n")
print("Seleccione operacion.\n1.- Suma.\n2.- Resta.\n3.- Divicion.\n4.- Multiplicacion.\n")
selec = input("Opcion: ")
if selec == "1": #Aqui se hace la suma
    print("\nIngrese valores.\n")
    num1 = int(input("valor1: ")) #Se ingresa un valor numerico (INT)
    num2 = int(input("valor2: ")) #Se ingresa un valor numerico (INT)
    res = num1 + num2 # se guarda el resultado en variable "res"
    print(f"\nResultado.\n{num1} + {num2} = {res}") #Uso funcion "f" para mostar el resultado.
elif selec == "2": #Aqui se hace la resta
    print("\nIngrese valores.\n")
    num1 = int(input("valor1: "))
    num2 = int(input("valor2: "))
    res = num1 - num2
    print(f"\nResultado.\n{num1} - {num2} = {res}")
elif selec == "3": #Aqui se hace la divicion
    print("\nIngrese valores.\n")
    num1 = int(input("valor1: "))
    num2 = int(input("valor2: "))
    res = num1 / num2
    print(f"\nResultado.\n{num1} / {num2} = {res}")
elif selec == "4": #Aqui se hace la multiplicacion
    print("\nIngrese valores.\n")
    num1 = int(input("valor1: "))
    num2 = int(input("valor2: "))
    res = num1 * num2
    print(f"\nResultado.\n{num1} x {num2} = {res}")
else:
    print("\nOpcion Invalida.") 
    #Este mensaje se muestra cuando escribes cualquier cosa en las opciones