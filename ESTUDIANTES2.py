
class Estudiante:
    
     
    def __init__(self, nombre, edad, calificacion):
        self.nombre = nombre
        self.edad = edad
        self.calificacion = calificacion
    


    def verificar_estado(self):
        if self.calificacion >= 3.0:
            print(self.nombre, "APROBÓ la materia ✅")
        else:
            print(self.nombre, "REPROBÓ la materia ❌")
    
    
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Calificación:", self.calificacion)
        
        
nombre = input("Ingrese el nombre: ")
edad = int(input("Ingrese la edad: "))
calificacion = float(input("Ingrese la calificación: "))

estudiante1 = Estudiante(nombre, edad, calificacion)

estudiante1.mostrar_informacion()
estudiante1.verificar_estado()

 
