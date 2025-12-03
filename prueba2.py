#CONTROL #2 ESTUDIANTES
print("_________Bienvenido al programa registro y resumen de notas por estudiante__________")
promedio=0
estudiantesdiccionario={} #diccionario vacio
suma=0
listanotas=[] #se crea lista vacia


estudianteNro=int(input("Ingrese la cantidad de estudiantes: ")) #se ingresa la cantidad de estudiantes

cantidad_notas=0 #variable en 0 de notas
nota=0

while estudianteNro >0:  #validacion si el numero es > a 0
    for i in range(0,estudianteNro):      
        nombre=input("Ingrese el nombre del estudiante: ")
        estudiantesdiccionario[nombre] = " "
        cantidad_notas=int(input("Ingrese el Numero de notas: "))
        for i in range(0,cantidad_notas):
            
            nota=float(input("Ingrese la nota: "))
            listanotas.append(nota)
            
            estudiantesdiccionario[nombre] = listanotas
            
        listanotas=[]
        
    nombrepromedio=input("Ingrese el nombre del estudiante para calcular su promedio: ")
    
            
        

          
    print(estudiantesdiccionario)  

                              
#for i in estudiantesdiccionario:
            














    
"""
print("_________Bienvenido al programa registro y resmen de notas por estudiante__________")
estudiantesdiccionario={} #diccionario vacio
listanotas=[] #se crea lista vacia

sumacontador=0 #contador
estudianteNro=int(input("Ingrese la cantidad de estudiantes: ")) #se ingresa la cantidad de estudiantes
cantidad_notas=0 #variable en 0 de notas
nota=0

while estudianteNro >0:  #validacion si el numero es > a 0
    for i in range(1,estudianteNro):      
        nombre=input("Ingrese el nombre del estudiante: ")
        estudiantesdiccionario[nombre] = " "
        cantidad_notas=int(input("Ingrese el Numero de notas: "))
        for i in range(0,cantidad_notas):
            
            nota=float(input("Ingrese la nota: "))
            listanotas.append(nota)
            
        estudiantesdiccionario[nombre] = listanotas
       
    print(estudiantesdiccionario)  
    
 """