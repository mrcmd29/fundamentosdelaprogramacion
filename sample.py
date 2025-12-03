import random

print("Bienvenidos al juego de Cachipún")

opciones = ["Piedra", "Tijera", "Papel"]

# Mostrar opciones y pedir al usuario una entrada válida
opcion_usuario = int(input("Ingrese su opción: \n 0) Piedra \n 1) Tijera \n 2) Papel \n: "))

while opcion_usuario not in [0, 1, 2]:
    print("Opción inválida. Intenta nuevamente.")
    opcion_usuario = int(input("Ingrese su opción: \n 0) Piedra \n 1) Tijera \n 2) Papel \n: "))

# Opción de la máquina
opcion_maquina = random.randint(0, 2)

print(f"\nTú elegiste: {opciones[opcion_usuario]}")
print(f"La máquina eligió: {opciones[opcion_maquina]}\n")

# Determinar el resultado
if opcion_usuario == opcion_maquina:
    print("¡Empate!")
elif (opcion_usuario == 0 and opcion_maquina == 1) or \
     (opcion_usuario == 1 and opcion_maquina == 2) or \
     (opcion_usuario == 2 and opcion_maquina == 0):
    print("¡Ganaste!")
else:
    print("Perdiste :(")
