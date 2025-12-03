#"""Cuenta regresiva : crea una función que acepte un número como entrada. 
#Devuelve una nueva lista que cuenta hacia atrás en uno, desde el número 
#(como el elemento 0) hasta 0 (como el último elemento).
#Ejemplo: la cuenta regresiva (5) debería devolver [5,4,3,2,1,0]""

#definicion de funcion
def cuentaregresiva(numero):
    lista_numeros=[] #definiendo una lista vacia
    for i in range(numero,-1,-1):
        #print(i)
        lista_numeros.append(i) #agregar numero a la lista
    return lista_numeros

resultado=cuentaregresiva(10) #capturo o asigno la lista retornada.

print(resultado)

