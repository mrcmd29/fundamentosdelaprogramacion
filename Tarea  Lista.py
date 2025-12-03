#solocitar al usuario el ingreso de nombre, apellido,
# edad, dirrcion y email y agregarlo a una lista y imprimir la lista
listabonita=[]
name = input("Porfavor ingresa tu nombre: ")
last_name = input("Ingresa tu apellido porfa: ")
age  = int(input("Porfavor ingresa tu edad plz: "))
address= input("Please Ingresa tu address please: ")
email = input("Ingresa porfa tu correo mierda: ")

listabonita.append(name)
listabonita.append(last_name)
listabonita.append(age)
listabonita.append(address)
listabonita.append(email)
print(listabonita)

print(f"Saludos maldito {listabonita[0]}, tienes {listabonita[2]} años deberias acostarte mas temprano")


