def pedir_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("⚠️ Por favor, ingrese un número mayor que 0.")
        except ValueError:
            print("⚠️ Ingrese un número válido.")

def pedir_float(mensaje):
    while True:
        try:
            nota = float(input(mensaje))
            if 1.0 <= nota <= 7.0:
                return nota
            else:
                print("⚠️ La nota debe estar entre 1.0 y 7.0.")
        except ValueError:
            print("⚠️ Ingrese un número válido (ej: 5.5).")

def ingresar_estudiantes():
    estudiantes = {}
    cantidad_estudiantes = pedir_entero("Ingrese la cantidad de estudiantes: ")

    for i in range(cantidad_estudiantes):
        nombre = input(f"\nIngrese el nombre del estudiante {i+1}: ")
        cantidad_notas = pedir_entero(f"¿Cuántas notas tiene {nombre}? ")

        notas = []
        for j in range(cantidad_notas):
            nota = pedir_float(f"Ingrese la nota {j+1} de {nombre}: ")
            notas.append(nota)
        estudiantes[nombre] = notas

    return estudiantes

def calcular_promedios(estudiantes):
    promedios = {}
    print("\n📊 Resultados por estudiante:")
    for nombre, notas in estudiantes.items():
        promedio = sum(notas) / len(notas)
        print(f"{nombre}: {notas} - Promedio: {promedio:.2f}")
        promedios[nombre] = promedio
    return promedios

def mostrar_mejor_peor(promedios):
    mejor_estudiante = max(promedios, key=promedios.get)
    peor_estudiante = min(promedios, key=promedios.get)

    print("\n🏆 Resultados finales:")
    print(f"Mejor promedio: {mejor_estudiante} ({promedios[mejor_estudiante]:.2f})")
    print(f"Peor promedio: {peor_estudiante} ({promedios[peor_estudiante]:.2f})")

def main():
    print("_________Bienvenido al programa registro y resumen de notas por estudiante__________")
    estudiantes = ingresar_estudiantes()
    promedios = calcular_promedios(estudiantes)
    mostrar_mejor_peor(promedios)

main()
