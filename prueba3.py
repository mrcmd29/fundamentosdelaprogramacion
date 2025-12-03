print("_________Bienvenido al programa registro y resumen de notas por estudiante__________")

estudiantesdiccionario={} #diccionario vacio que almacena los estudiantes con sus notas
listanotas=[] #se crea lista vacia
estudianteNro=int(input("Ingrese la cantidad de estudiantes: ")) #se ingresa la cantidad de estudiantes
cantidad_notas=0 #variable en 0 de notas
nota=0 #almacena las notas 
comp={} #guarda los promedios para ver cual es el mejor o peor

while estudianteNro >0:  #validacion si el numero es > a 0
    for i in range(0,estudianteNro): 
        nombre=input(f"\nIngrese el nombre del estudiante {i+1}: ") #se pide el nombre del estudiante
        estudiantesdiccionario[nombre] = " " 
        cantidad_notas=int(input(f"Cuantas notas tiene {nombre}: ")) #se ingrese la cantidad de notas
        for e in range(0,cantidad_notas):
            nota=float(input(f"Ingrese la nota {e+1}: ")) 
            listanotas.append(nota) #agrega las notas a la lista
            estudiantesdiccionario[nombre] = listanotas #
        listanotas=[]
        
    print("Los resultados: ") #calcular los resultados y ver el promedio
    for nomb, notas in estudiantesdiccionario.items():
        res = sum(notas) / len(notas)
        print(f"{nomb}: {notas} - Promedio: {res:.2f}")
        comp[nomb] = res
        
    print("Entonces") ## variables para almacenar el mejor y peor promedio y los nombres
    
    est_do_nomb = ""
    est_up_nomb = ""
    up_prom = 0
    do_prom = 7.0
     # recorremos los promedios guardados en el diccionario comp
    for nombr, promed in comp.items():
        if promed > up_prom:
            up_prom = promed
            est_up_nomb = nombr
        if promed < do_prom:
            do_prom = promed
            est_do_nomb = nombr
        ##se muestra el estudiante con el mejor promedio
    print(f"Mejor promedio: {est_up_nomb} ({up_prom:.2f})")
    print(f"Peor promedio: {est_do_nomb} ({do_prom:.2f})")
    break