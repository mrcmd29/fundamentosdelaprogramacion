#solicitar al usuario el ingreso de nombre,rut, edad, dirrecion y telefono, llenar el objeto y
#validar si esta logeado o no...

nombre=input("Ingrese su nombre: ") #se le solicita los datos al usuario mediante inputs 
rut=float(input("Ingrese su rut (Sin puntos y sin digito verificador): "))
edad=int(input("Ingrese su edad: "))
direccion=input("Ingrese su dirreccion: ")
telefono=int(input("Ingrese su telefono: "))

class Datos(): #molde Datos con la info 
    def __init__(self,nombre,rut,edad,direccion,telefono):
        
     self.rut=rut 
     self.nombre=nombre
     
     self.edad=edad
     self.direccion=direccion
     self.telefono=telefono
     self.loged=False
    def login(self):
        print(self.nombre,self.rut,self.edad,self.direccion,self.telefono)
        
        self.loged=True  
user = Datos(nombre,rut,edad,direccion,telefono) #se crea un objeto user con las variables

user.login() #llamando a la funcion login
if user.loged:
    print(f"Estimado {nombre}, usted se encuentra logeado")
else:   
    print(f"Estimado{nombre} ud no esta logeado")

          

