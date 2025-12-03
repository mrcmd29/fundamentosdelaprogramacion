#Promedio
name=(input("Ingrese el nombre del estudiante:"))
nm1=float(input(f"{name} Ingrese la primera nota:"))

nm2=float(input(f"{name} Ingrese la segunda nota:"))

nm3=float(input(f"{name} Ingrese la tercera nota:"))

res=(nm1+nm2+nm3)/3
if res < 4:
    print(res)
    print("Usted esta Reprobado")
if res > 4:
    print(res)
    print("Aprobado")
    
