#lista es un cojunto de datos mutable que puede contener distintos tipos de datos
tupla=()   #<<<<<<
Lista_vacia = [] #<<<<<<
print(type(Lista_vacia))  #type sirve para identificar el tipo de variable que se esta usando.
ninjas = ['Naruto','Sasuke','Sakura']
print(ninjas[2]) 	# salida: Sakura
ninjas[0] = 'lee' #Sobrescribir elemento en la pocision 0
ninjas.append ('Kiba')
ninjas.append ("Jorge")
print(ninjas)	# salida: [‘Naruto’, Sasuke', ‘Sakura', ‘Kiba'] #append agrega un elemento al final de la lista
ninjas.pop()
print(ninjas)	# salida: [‘Naruto’, Sasuke', ‘Sakura’] #pop elimina el ultimo elemento de la lista
ninjas.pop(1)   #elimina la posicion 2 en este caso sasuke
print(ninjas)	# salida: [‘Naruto’, Sasuke', ‘Sakura’]
