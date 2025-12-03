Diccionario = {}

def registroEstudiante(cantidadEstudiante): #Funcion que toma la cantidad de estudiantes
    for i in range(0,cantidadEstudiante):
        nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")
        listaNotas = []
        cantidadNota = int(input(f"Ingrese la cantidad de notas de {nombre}: "))
        for e in range(0,cantidadNota):
            Notas = float(input(f"Ingrese la nota {e+1}: "))
            listaNotas.append(Notas)
            Diccionario[nombre] = listaNotas
            print(Diccionario)
            
comparacion = {}
def promedio():
    for nombre, nota in Diccionario.items():
        res = sum(nota) / len(nota)
        print(f"{nombre}: {nota}  Promedio: {res}")
        comparacion[nombre] = res

def compararPromedio():
    mejorPromedio = 0       # empezamos con el valor más bajo posible
    peorPromedio = 7        # empezamos con el valor más alto posible
    mejor_estudiante = ""
    peor_estudiante = ""
    
    for nombre, promedio in comparacion.items():
        # Buscar mejor promedio
        if promedio > mejorPromedio:
            mejorPromedio = promedio
            mejor_estudiante = nombre

        # Buscar peor promedio
        if promedio < peorPromedio:
            peorPromedio = promedio
            peor_estudiante = nombre

    # 👇 OJO: los print van al final, no dentro del for
    print(f"Mejor promedio: {mejor_estudiante} con {mejorPromedio}")
    print(f"Peor promedio: {peor_estudiante} con {peorPromedio}")

cantidadEstudiante = int(input("¿Cuantos estudiantes desea registrar?: "))

registroEstudiante(cantidadEstudiante)
promedio()
compararPromedio()

            
    
        
        
        
    