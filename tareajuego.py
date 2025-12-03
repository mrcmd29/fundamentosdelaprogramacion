import random #Importamos random
print("______________Bienvenido_____________") #Saludo
options=["Tijeras","Piedra","Papel"] #Lista con las opciones del juego

user_name=input("Ingrese el nombre del jugador: ") #Se pide el ingreso del nombre del jugador

user_option=int(input("Ingrese su opción: \n 0) Tijera \n 1) Piedra \n 2) Papel \n  :")) #Selectora de opciones


while user_option != 0 and user_option != 1 and user_option != 2: #Bucle en caso de que eliga otra opcion
        print(f"{user_name}, intente de nuevo")
        user_option=int(input("Ingrese su opción: \n 0) Tijera \n 1) Piedra \n 2) Papel \n  :"))
pc_options = random.randint(0,2)

print(f"Has elegido {options[user_option]}")
print(f"PC eligió {options[pc_options]}")

if user_option == pc_options: #si la opcion del usuario es el mismo que el de la maquina
    print(f"{user_name} Empate")
elif   (user_option == 0 and pc_options == 2) or \
     (user_option == 1 and pc_options == 0) or \
     (user_option == 2 and pc_options == 1):
        print("Ganaste")
else:
    print("perdiste")