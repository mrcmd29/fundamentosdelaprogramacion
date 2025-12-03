import os #libreria del sistema para limpiar la pantalla
import time #libreria de tiempo... tiene la funcion de "esperar"

def calculadora():
    while True: #while para mantener el script funcionando
        #reinicio de variables
        res = ""
        num1 = ""
        num2 = ""
        res = ""
        cont = ""
        
        os.system('cls' if os.name == 'nt' else 'clear') #Limpio pantalla
        print("============\nCalculadora\n============\n")
        print("Seleccione operacion.\n1.- Suma.\n2.- Resta.\n3.- Divicion.\n4.- Multiplicacion.\n5.- Salir\n")
        selec = input("Opcion: ")
        
        while True: #while para comprobacion de opciones
            os.system('cls' if os.name == 'nt' else 'clear') #limpia pantalla
            #IF para acciones segun opcion elegida
            if selec == "1": #Aqui se hace la suma
                print("Ingrese valores.\n")
                num1 = int(input()) #Se ingresa un valor numerico (INT)
                print(" + \n")
                num2 = int(input()) #Se ingresa un valor numerico (INT)
                res = num1 + num2 # se guarda el resultado en esta variable
                os.system('cls' if os.name == 'nt' else 'clear') #Limpio pantalla
                print(f"Resultado.\n{num1} + {num2} = {res}\n\nDesea continuar? Y/N") #Uso funcion "f" para mostar el resultado mas una comprobacion por si quiere seguir usando el programa.
                cont = input().lower() #lower es para transformar el texto en minuscula
                if cont == "y": #si es "y" el while se rompe, si es cualquier otra cosa, se finaliza.
                    break #este while se rompe, recordar que hay un while mas en ejecucion
                else:
                    return # esto provoca que salgas de la funcion "def", y como no hay nada afuera de la funcion, el codigo se detiene.
            elif selec == "2": #Aqui se hace la resta
                print("Ingrese valores.\n")
                num1 = int(input())
                print(" - \n")
                num2 = int(input())
                res = num1 - num2
                os.system('cls' if os.name == 'nt' else 'clear')
                print(f"Resultado.\n{num1} - {num2} = {res}\n\nDesea continuar? Y/N")
                cont = input().lower()
                if cont == "y":
                    break
                else:
                    return
            elif selec == "3": #Aqui se hace la divicion
                print("Ingrese valores.\n")
                num1 = int(input())
                print(" / \n")
                num2 = int(input())
                res = num1 / num2
                os.system('cls' if os.name == 'nt' else 'clear')
                print(f"Resultado.\n{num1} / {num2} = {res}\n\nDesea continuar? Y/N")
                cont = input().lower()
                if cont == "y":
                    break
                else:
                    return
            elif selec == "4": #Aqui se hace la multiplicacion
                print("Ingrese valores.\n")
                num1 = int(input())
                print(" x \n")
                num2 = int(input())
                res = num1 * num2
                os.system('cls' if os.name == 'nt' else 'clear')
                print(f"Resultado.\n{num1} x {num2} = {res}\n\nDesea continuar? Y/N")
                cont = input().lower()
                if cont == "y":
                    break
                else:
                    return
            elif selec == "5": #Aqui se finaliza la ejecucion por la opcion "salir"
                print("Hasta pronto!\nAdios. (^o^)/")
                return
            else: #En caso de no usar ninguna de las opciones permitidas...
                print("Opcion Incorrecta\nPorfavor seleccione una opcion valida.")
                time.sleep(3) #Espera 3 segundos.
                break
                
calculadora()