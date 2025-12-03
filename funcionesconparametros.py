#Funciones con parametros

#saludar 1

def saludar(nombre): #variable de la definicion de la funcion
    print(f"Hola, {nombre}!")
    
saludar("ana") #<-- #argumento
saludar(100)
saludar(True)
#saludar() TypeError: saludar() missing 1 required positional argument: 'nombre' #FALTA ARGUMENTO.