"""En un colegio se evalua a la seccion 4ºA, donde las unidades curriculares a evaluar son:
matematica, fisica y castellano.
1.- Se quiere determinar cual fue el mayor promedio entre las 3 unidades
2.- cuantos alumnos aprobaron cada unidad?
3.-y cual es el promedio general de la seccion
0,5.-la cantidad de alumnos puede ser variable """

#variables
x=1
notas = 0
sumaNotas = 0
promMate = 0
promFis = 0
promCaste = 0
mayorProm = 0
promTotal = 0

mateAprob = 0
fisAprob = 0
casteAprob = 0

#Se solicita la cantidad de datos con las que se trabajaran
total=int(input("Por favor indique la cantidad de alumnos que poseen notas en las tres unidades curriculares: "))

#Promedio de notas de matematicas
while x<=total:
    while notas < 1 or notas > 20:
        print("por favor introduzca las notas del alumno Nº", x , "de matematicas" , end=": ")
        notas=int(input(""))
        if notas < 1 or notas > 20:
            print("!!!Por favor introduzca la nota dentro de los valores establecidos (1-20)")
    if notas >= 12:
        mateAprob+=1
    sumaNotas = sumaNotas + notas
    x+=1
    notas=0
promMate=sumaNotas/total
if   promMate > mayorProm:
    mayorProm = promMate

#Promedio de notas de fisica
sumaNotas = 0
forTotal=total+1

for x in range(1 , forTotal):
    while notas < 1 or notas > 20:
        print("por favor introduzca las notas del alumno Nº", x , "de fisica" , end=": ")
        notas=int(input(""))
        if notas < 1 or notas > 20:
            print("!!!Por favor introduzca la nota dentro de los valores establecidos (1-20)")
    if notas >= 12:
        fisAprob= fisAprob + 1
    sumaNotas = sumaNotas + notas
    notas=0
promFis = sumaNotas/total

if promFis > mayorProm:
    mayorProm = promFis

#Promedio de notas de castellano
sumaNotas = 0
x = 1
while x <= total:
    while notas < 1 or notas > 20:
        print("por favor introduzca las notas del alumno Nº", x , "de castellano" , end=": ")
        notas=int(input(""))
        if notas < 1 or notas > 20:
            print("!!!Por favor introduzca la nota dentro de los valores establecidos (1-20)")
    if notas >= 12:
        casteAprob+=1
    sumaNotas = sumaNotas + notas
    x = x + 1
    notas = 0
promCaste = sumaNotas/total

if promCaste > mayorProm:
    mayorProm = promCaste

#Promedio General
promTotal = (promMate+promFis+promCaste)/total

#Resultados
print("el mayor promedio de las 3 unidades es de" , mayorProm , "ptos")
print("La cantidad de alumnos que aprobaron en: *Matematica:" , mateAprob , " *Fisica:" , fisAprob , " *Castellano:" , casteAprob)
print("El promedio que tiene la seccion es de: " , promTotal , "ptos")