#solicitar al usuario el ingreso de mi edad, y validar si es menor de edad, mayor de edad y si es mayor si es adulto mayor
#agrupar los datos
# x < 18
# x > 18
# x > 60

edad=int(input("Ingrese su edad:"))

if edad > 18:
    print("Usted es mayor de edad")
elif edad > 60:
    print("Usted es adulto mayor")

elif edad < 18: 
    print("Usted es menor edad")
else: 
     print("Usted cumple la edad necesaria")


    
