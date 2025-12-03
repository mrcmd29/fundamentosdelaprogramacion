class persona: #definicion de objeto o clase = maqueta o molde
    def __init__(self):
     self.rut="1-9"
     self.nombre="Jorge"
     self.apellido="Mendoza"
     self.edad=29
     self.direccion="Casa"
     self.telefono="+56996482520"
     self.correo="mendozajorge17@hotmail.com"
     
 #instancia de la clase (creacion del objeto)
jorge = persona() #acaba de crear el objeto Jorge
jorge.rut="2-8"
juan = persona()

print(juan.rut)
print(jorge.rut)


     

#class mascota:
#    pass
#perro=mascota()

#existe los metodos iniciales o clase principial (metodo magico) llamado init