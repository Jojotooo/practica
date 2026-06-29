"""en un colegio se evalua a la seccion de 4ª A, donde las unidades curriculares a evaluar son:
Matematicas, Fisica, Castellano
1.- se quiere determinar cual fue el mayor promedio entre los 3 unidades
2.- ¿cuantos alumnos aprobaron cada unidad?
3.- y cual es el promedio general de la seccion
-la cantidad de alumnos puede ser variable"""

class Alumno:
    def __init__(self,nombre:str,notas:dict[str, float]={}):
        self.nombre=nombre
        self.notas=notas
    def __str__(self):
        return f"nombre {self.nombre}" 
    def promedio(self):
        total=0
        for nota in self.notas.values():
            total += nota
        return total / len(self.notas)


limit=int(input("ingresa cantidad: "))


while limit>0:
    limit-=1
    nombre=input("Nombre: ")
    notas={}
    nota_matematica=float(input("Nota de Matematica: "))
    nota_fisica=float(input("Nota de Fisica: "))
    nota_castellano=float(input("Nota de Castellano: "))
    notas["castellano"]=nota_castellano
    notas["fisica"]=nota_fisica
    notas["matematicas"]=nota_matematica
    alumno=Alumno(nombre=nombre,notas=notas)
    print(alumno)
    print(f"faltan {limit} alumnos")
    print(alumno.promedio())
    
          
