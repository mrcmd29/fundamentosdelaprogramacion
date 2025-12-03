"""solicitar al usuario, cuanto dinero en dolares y peso chileno se 
necesita para maxpotear 
un personaje en el genshin inpact el programa debe tener un menú y debe incluir 
funciones"""

#Informacion importante: 201.600 primogenas para llevar a c6


import os
import time


print("___________Bienvenido al nuevo sistema calculo gachero____________ ")
userName=input("Ingrese su nombre: ") #solicitamos el usuario el nombre para mas formalidad.
os.system('cls')
print(f"Estimado {userName} Escoja un juego: ") 

def menugachero():
    print("\n 1. [Genshin Impact]  \n 2. [Arknights(not working)] \n 3. [????] \n 4. [????]")

def menugachero2():
    print("\n 1. [Max pot en dolares]) \n 2. [Max pot en peso chileno] ")
 #Menu gachero
    

menugachero()


selecc=input(" ")
os.system('cls')
while True:
    
    if selecc == "1":
        
        print(f"Estimado {userName}, ¿Qué necesitas hacer?")
        menugachero2()
        selecc=input(" ")
        if selecc == "1":
            print(f"Estimado {userName} usted necesita $3,099.69 USD para maxpotear de 0 a c6")
            time.sleep(5)==os.system('cls')
        elif selecc == "2":
            print(f"Estimado {userName} usted necesita $2.938.056 CLP de 0 a c6")
            time.sleep(5)
            break
       
                
            

    





    
    

