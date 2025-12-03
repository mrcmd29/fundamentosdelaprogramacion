class Banco():
    def __init__(self,intereses,saldo):
        self.interes=intereses
        self.saldo=saldo
        
        
    def deposito(self,monto): #metodo
        self.saldo+=monto
        return self
    def giro(self,monto):
        self.saldo-=monto
        if monto < 0:
            print("No hay saldo suficiente")
        return self
    
    def informacion(self):
        print(f"El saldo es: {self.saldo}")
        return self



class Persona(): #definicion de objeto o clase = maqueta o molde
    def __init__(self,nombre,rut,edad,):
     self.rut=rut# ""       #"1-9"
     
     self.nombre=nombre#""   #"Jorge"
     self.apellido="Mendoza"
     self.edad=edad
     self.direccion="Casa"
     self.telefono="+56996482520"
     self.correo="mendozajorge17@hotmail.com"
     self.loged=False
     self.cuenta=Banco(0,0)
    def login(self): #metodo
       
        
        print(self.nombre,self.rut,self.correo,self.edad)
        self.loged = True
    def operacion_banco(self,monto):
        self.cuenta.deposito(monto).informacion()
            
 #instancia de la clase (creacion del objeto)
jorge = Persona("jorge","10-8",20) #acaba de crear el objeto Jorge
jorge="1-2"
juan = Persona("juan", "20-40",20)
ariel = Persona("Compañero","05-07-2025",20)

#print(juan.loged)   
#print(ariel.loged)  


 
bancojorge=Banco(0,50000)     
bancojorge.informacion().deposito(100000).giro(400000).informacion()
#class mascota:
#    pass
#perro=mascota()

#existe los metodos iniciales o clase principial (metodo magico) llamado init