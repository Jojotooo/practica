"""en un colegio se evalua a la seccion de 4to "A", donde las unidades
curriculares a evaluar son: MATEMATICA, FISICA, CASTELLANO
SE QUIERE DETERMINAR: cual fue el mayor promedio entre las 3 unidades,
cuantos alumnos aprobaron cada unidad, y cual es el promedio general de la
seccion, la cantidad de alumnos puede ser variable"""

#PETICION DE CANTIDAD DE ALUMNOS CON BUCLLE PARA VALIDAR LA ENTRADA DE DATOS
cantidadAlumnos=0
i=0
print("ingrese la cantidad de alumnos")
while cantidadAlumnos<=0:
    cantidadAlumnos = int(input())
    if cantidadAlumnos<=0:
        print("ingrese una cantidad de alumnos valida")

#Declaracion de LISTAS
estudiantes = [None] * cantidadAlumnos
matematica = [None] * cantidadAlumnos
fisica = [None] * cantidadAlumnos
castellano = [None] * cantidadAlumnos   

for i in range(cantidadAlumnos):
    estudiantes[i]=input("Ingrese el nombre del alumno numero: " + str(i+1))
    matematica[i]=int(input("Ingrese la nota de matematica del alumno numero: " + str(i+1)))
    fisica[i]=int(input("Ingrese la nota de fisica del alumno numero: " + str(i+1)))
    castellano[i]=int(input("Ingrese la nota de castellano del alumno numero: " + str(i+1)))









"""
totalAlumno=?
notaFisica=
notaMatematica=
notaCastellano=

acumM
acumF
acumC"""
