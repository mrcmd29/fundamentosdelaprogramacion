Diccionario = {} #Diccionario vacio para guardar Nombre : Notas 

Nombre = input("Ingrese su nombre: ") #Solicitud al usuario para llenar este diccionario
Nota = float(input("Ingrese su nota: "))

Diccionario[Nombre] = Nota #Ingresar los datos al diccionario 

for i in Diccionario.values(): #Recorremos con un for solo los valores del diccionario
    if i >= 4.0: #Validar si el valor del diccionario es mayor o igual a 4.0
        print("Aprobado")
    else:                  #Print en consola mostrando el resultado
        print("Reprobado")