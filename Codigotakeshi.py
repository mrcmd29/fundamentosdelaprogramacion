print("Bienvenido al Sistema Kero.V2\nPorfavor Identifiquese.")

nom = input("Ingrese su nombre: ")
ape = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
if edad > 100:
    while True:
        edad = int(input("Edad invalida.\nIngrese su edad: "))
        if edad < 100:
            break
sexo = input("Ingrese su sexo: ")
if sexo == 'hombre':
    pass
elif sexo == 'mujer':
    pass
else:
    while True:
        sexo = input("Sexo invalido.\nPorfavor ingresar un sexo valido.")
        if sexo == 'hombre':
            break
        elif sexo == 'mujer':
            break

print(f"\nHas accedido como {nom} {ape} con {edad} años.\nBienvenido al sistema!.")