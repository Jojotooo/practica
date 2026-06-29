#Declaracion de variables
contador=0
i=1
sumaDeventas=0
arrayVenta=[]
vTotales=5

#Bucle para guardar las ventas en un "array"
while contador<vTotales:
    print("Ingrese la venta numero:" ,i)
    venta=int(input())
    i+=1    
    contador+=1
    arrayVenta.append(venta)

#Bucle para sumar el array     
i=0

while i<5:
    #print("La venta numero",i+1,"es: ",arrayVenta[i])
    sumaDeventas=arrayVenta[i] + sumaDeventas
    #print("La suma de las ventas es:",sumaDeventas)
    i+=1

#Generacion del promedio
promedio=sumaDeventas/3
print(promedio)