import random
print("Bienvenidos al juego de cachipun")
 #consultar tarea random #tiene que elegir la posicion
opciones=["Tijera", "Piedra", "Papel" ] #consultar por random
opcionmaquina= random.randint(0,2)

opcionusuarion=int(input("Ingrese su opcion: \n 0) Piedra \n 1) Tijera \n 2) Papel \n  :"))

while opcionusuarion != 0 and opcionusuarion != 1 and opcionusuarion != 2:
        
        opcionusuarion=int(input("Ingrese su opcion: \n 0) Piedra \n 1) Tijera \n 2) Papel \n  :"))
        
if   (opcionusuarion == 0 and opcionmaquina) or  \
     (opcionusuarion == 1 and opcionmaquina ) or \
     (opcionusuarion == 2  and opcionmaquina ): 
      
        print("Empate")      
        
        
        
    
elif  (opcionusuarion == 0 and opcionmaquina == "Tijera") or  \
      (opcionusuarion == 1 and opcionmaquina == "Papel")  or  \
      (opcionmaquina  == 1 and opcionmaquina == "Piedra"):
    
      print("Ganaste")


else: 
    "Perdiste"      
#print("Fuera del while")
            
        
