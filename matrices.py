m = 5
n = 3
matriz=[0]*m

i=0
while i < n:
    matriz[i]=[0]*n
    i+=1

i=0
while i < m:
    j=0
    while j < n:
        x = input("Ingrese valor: ")
        matriz[i][j] = x
        j+=1

    i+=1 

print("Matriz final" , matriz)       