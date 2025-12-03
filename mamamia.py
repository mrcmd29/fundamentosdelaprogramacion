#Grande Tamaño: dada una lista, escriba una función que cambie todos los números positivos de la lista a "big".
#Ejemplo: ran_tamanio= [- 1, 3, 5, -5] devuelve la misma lista, pero cuyos valores son ahora [-1, "big", "big", -5]

gran_tamaño=[-1,3,5,-5]

def big():
    for i in range(len(gran_tamaño)):
        if gran_tamaño[i] > 1:
            gran_tamaño[i] = "big"
            print(f"Tu lista es {gran_tamaño}")
        
big()

#Contar positivos : dada una lista de números, cree una función para reemplazar el último valor con el número de valores positivos. (Tenga en cuenta que cero no se considera un número positivo).
#Ejemplo: contar_positivos=[- 1, 1, 1,1 ], cambia la lista original a [-1, 1, 1, 3] y la imprime
#Ejemplo: contar_positivos=[1, 6, -4, -2, -7, -2], cambia la lista a [1, 6, -4, -2, -7, 2] y la imprime

