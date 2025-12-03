# Importamos la función mean para calcular promedios fácilmente
from statistics import mean  

# -------------------------------
# Función que registra estudiantes y sus notas
# -------------------------------
def registro_estudiantes(cantidad):
    """
    Pide al usuario los nombres de los estudiantes y sus notas.
    Devuelve un diccionario con el formato:
    { "Nombre": [notas] }
    """
    estudiantes = {}  # Diccionario vacío

    # Recorremos la cantidad de estudiantes usando for
    for i in range(cantidad):
        nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")

        # Lista donde se guardarán las notas del estudiante
        notas = []

        # Pedir cuántas notas tiene este estudiante
        cantidad_notas = int(input(f"¿Cuántas notas tiene {nombre}?: "))

        # Bucle for para pedir cada nota
        for j in range(cantidad_notas):
            nota = float(input(f"Ingrese la nota {j+1}: "))

            # Validamos que la nota esté entre 1.0 y 7.0
            while nota < 1.0 or nota > 7.0:
                print("❌ La nota debe estar entre 1.0 y 7.0")
                nota = float(input(f"Ingrese nuevamente la nota {j+1}: "))

            notas.append(nota)  # Guardamos la nota en la lista

        # Guardamos en el diccionario: nombre -> lista de notas
        estudiantes[nombre] = notas

    return estudiantes


# -------------------------------
# Función que calcula y muestra promedios
# -------------------------------
def calcular_promedios(estudiantes):
    """
    Recibe el diccionario de estudiantes y calcula el promedio de cada uno.
    Devuelve otro diccionario con los promedios.
    """
    promedios = {}

    for nombre, notas in estudiantes.items():
        prom = mean(notas)  # Promedio de las notas
        promedios[nombre] = prom
        # Mostramos resultados parciales
        print(f"{nombre}: {notas}  -> Promedio: {prom:.2f}")

    return promedios


# -------------------------------
# Función que compara promedios
# -------------------------------
def comparar_promedios(promedios):
    """
    Busca y muestra el estudiante con mejor y peor promedio.
    """
    mejor = max(promedios, key=promedios.get)  # Nombre con mayor promedio
    peor = min(promedios, key=promedios.get)  # Nombre con menor promedio

    print("\n--- RESUMEN ---")
    print(f"Mejor promedio: {mejor} ({promedios[mejor]:.2f})")
    print(f"Peor promedio: {peor} ({promedios[peor]:.2f})")


# -------------------------------
# Programa principal
# -------------------------------
# Validamos que la cantidad de estudiantes sea mayor que 0 con un while
cantidad = 0
while cantidad <= 0:
    cantidad = int(input("¿Cuántos estudiantes desea registrar?: "))
    if cantidad <= 0:
        print("❌ Debe ingresar un número mayor que 0.")

# Registro, cálculo y comparación
estudiantes = registro_estudiantes(cantidad)
promedios = calcular_promedios(estudiantes)
comparar_promedios(promedios)
