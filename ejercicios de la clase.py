#solocitar al usuario el ingreso de nombre, apellido, edad, dirrcion y email y agregarlo a una lista y imprimir la lista
datosusuario=[] #Lista vacia

edad = input("Ingrese su edad")
nombre = input("Ingrese su nombre")
apellido = input("Ingrese su apellido")
direccion = input("Ingrese su direccion")
email = input("Ingrese su email")


datosusuario.append(nombre)
datosusuario.append(edad)      #Imprimir un mensaje de saludo al usuario Hola israel palma tienes 45 años y vives en temuco
datosusuario.append(direccion)
datosusuario.append(email)
print(datosusuario)

print("Hola", datosusuario[0])
