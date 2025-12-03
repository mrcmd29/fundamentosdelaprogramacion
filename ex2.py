#contar_positivos=[-1,1,1,1]
#for posicion in range (0,(contar_positivos)):
    #if contar_positivos[posicion] >4:
        #contar_positivos[3]=3
        
#print(contar_positivos)        

lista2=[-1,1,1,1]
contador=0
for p in range(0,len(lista2)):
    if lista2[p]>0:
        contador+=1 #contador = contador +1 contador++
if contador >0:
    #lista2[len(lista2)-1]=contador#[len(lista2)-1] Siempre va hacer la ultima posicion.
    lista2[-1]=contador
print(lista2)
print(lista2[-1])  
print(lista2[-2])    
print(lista2[-3])   
print(lista2[-4])    
