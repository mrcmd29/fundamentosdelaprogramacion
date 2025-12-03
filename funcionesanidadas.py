
#z=10 #variable global
def mayor(x,y):  #scope es el espacio y mueren las variables #variable local
    def mensaje():
        print("Calculando el mayor")
    mensaje()
    return z if x > y else y
    #return x if x > y else y

print(mayor(5,4)) #el resultado es el numero mayor 5    
#print(x) #no puede ser llamado 
z=10
print(z)