"""en un colegio se evalua a la seccion de 4to "A", donde las unidades
curriculares a evaluar son: MATEMATICA, FISICA, CASTELLANO
SE QUIERE DETERMINAR: cual fue el mayor promedio entre las 3 unidades,
cuantos alumnos aprobaron cada unidad, y cual es el promedio general de la
seccion, la cantidad de alumnos puede ser variable"""


i=0
#lista de materias
materias=[matematica, fisica, castellano]


print("Ingrese el total de alumnos")
total=int(input)
while i<total:
    print("Ingrese la nota