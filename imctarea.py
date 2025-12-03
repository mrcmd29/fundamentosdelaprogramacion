#CALCULA EL IMC CON NOTA

print("Bienvenido Usuario")
name=(input("Ingrese su nombre:"))

peso=float(input("Ingrese su peso en KG porfavor:\a"))

altura=float(input("Ingrese su estatura en metros (ejemplo 1.65):\a"))


res=peso/(altura*altura)
print(f"{name} Su IMC es {res:.2f} gracias por su tiempo")
if res < 18.49:
    print(" y usted se encuentra bajo de peso, debe alimentarse más")
    
elif res > 29.99:
    print(" y usted se encuentra con sobre peso, le sugiero ver un medico")
    
else:
    print("y su peso se encuentra en un rango saludable")
    