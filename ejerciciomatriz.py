#cargar una matriz de 5x3
fila=5
columna=2
acumulador=0
#numero de filas
matriz=[None]*fila
print("primer print",matriz)

#numero de columnas
i=0
while i<fila:
    matriz[i]=[None]*columna
    i+=1    
    print("segundo print",i,matriz)    

#cargar matriz
i=0
while i<fila:
    j=0
    print("tercer print",matriz)
    while j<columna:
        x=input("Ingrese valor: ")
        matriz[i][j]=x
        j+=1
        print(matriz)
        print("cuarto print",matriz)
    i+=1

i=0
j=0
"""while i<fila:
    while j<columna:
        if i==j:
            acumulador=x
    i+=1"""

        
