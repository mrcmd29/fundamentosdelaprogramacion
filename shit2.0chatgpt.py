import os

def suma(nombre):
    a = int(input("Ingrese el primer numero: "))
    b = int(input("Ingrese el segundo numero: "))
    res = a + b
    print(f"{nombre} EL RESULTADO ES {res}")

def resta(nombre):
    a = int(input("Ingrese el primer numero: "))
    b = int(input("Ingrese el segundo numero: "))
    res = a - b
    print(f"{nombre} EL RESULTADO ES {res}")

def multi(nombre):
    a = int(input("Ingrese el primer numero: "))
    b = int(input("Ingrese el segundo numero: "))
    res = a * b
    print(f"{nombre} EL RESULTADO ES {res}")

def divi(nombre):
    a = float(input("Ingrese el primer numero: "))
    b = float(input("Ingrese el segundo numero: "))
    try:
        res = a / b
        print(f"{nombre} EL RESULTADO ES {res}")
    except ZeroDivisionError:
        print("Error: no puedes dividir por 0")

print("Bienvenido a la Calculadora Jorgito")
nombre = input("Ingrese su nombre: ")

while True:
    os.system('cls')
    print("Operaciones: \n1.- SUMA\n2.- RESTA\n3.- MULTI\n4.- DIVI\n5.- SALIR")
    selectora = input("ELIGE OPERACION: ")

    if selectora == "1":
        print(f"Buena, {nombre} has elegido SUMA")
        suma(nombre)
    elif selectora == "2":
        print(f"Buena, {nombre} has elegido RESTA")
        resta(nombre)
    elif selectora == "3":
        print(f"Buena, {nombre} has elegido MULTI")
        multi(nombre)
    elif selectora == "4":
        print(f"Buena, {nombre} has elegido DIVI")
        divi(nombre)
    elif selectora == "5":
        print(f"{nombre} Adios")
        break
    else:
        print("Opción no válida")

    continuee = input("¿Quieres hacer otra operación? (s/n): ").lower()
    if continuee != "s":
        print(f"{nombre} Adios")
        break
