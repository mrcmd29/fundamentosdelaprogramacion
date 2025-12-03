import os
import time


print("[//////////////////////////Lista Calculadora//////////////////////////]")
datos=[]
nombre=input("Please Ingrese su nombre:")
os.system('cls')
apellido=input("Ingrese su apellido:")
os.system('cls')
edad=input("Ingrese su edad plz:")
os.system('cls')



datos.append(nombre)
datos.append(edad)
datos.append(apellido)


print(f"Bienvenido {datos[0]},{datos[2]}, tienes {datos[1]} años")
os.system('cls')

print(f"Wena {datos[0]} ¿Que deseas realizar? ")
while True:
    print("\n 1. [Sumar]  \n 2. [Restar] \n 3. [Dividir] \n 4. [Multiplicar]")
    seleck = input("Opcion: ")
    if seleck == "1":
        os.system('cls')
        print("Ingresa el primer numero:")
        nm1=int(input(""))
        print("Ingresa tu segundo numero:")
        nm2=int(input(""))
        print(f"El resultado de tu suma es:\n{nm1+nm2}")
        print("Espere 5 segundos para volver al menu")
        time.sleep(5)
    
    elif seleck == "2":
        os.system('cls')
        print("Ingresa el primer numero:")
        nm1=int(input(""))
        print("Ingresa tu segundo numero:")
        nm2=int(input(""))
        print(f"El resultado de tu resta es:\n{nm1-nm2}")
        print("Espere 5 segundos para volver al menu")
        time.sleep(5)
    elif seleck == "3":
        os.system('cls')
        print("Ingresa el primer numero:")
        nm1=int(input(""))
        print("Ingresa tu segundo numero:")
        nm2=int(input(""))
        print(f"El resultado de tu division es:\n{nm1/nm2}")
        print("Espere 5 segundos para volver al menu")
        time.sleep(5)
    elif seleck == "4":
        os.system('cls')
        print("Ingresa el primer numero:")
        nm1=int(input(""))
        print("Ingresa tu segundo numero:")
        nm2=int(input(""))
        print(f"El resultado de tu multiplicacion es:\n{nm1*nm2}")
        print("Espere 5 segundos para volver al menu")
        time.sleep(5)