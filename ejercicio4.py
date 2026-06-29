"""disene un programa que permita guardar 3 ventas y calcule el promedio de ellas
y determine si esta en los siguientes rangos <2500, 2500 y 5000, 5000 y 10000 o
>10000"""

"""
arrayVenta
i
venta
"""

#Declaracion de variables
contador=0
i=1
sumaDeventas=0
arrayVenta=[]

#Bucle para guardar las ventas en un array
while contador<3:
    print("Ingrese la venta numero:" ,i)
    venta=int(input())
    i+=1    
    contador+=1
    arrayVenta.append(venta)

#Bucle para sumar el array     
i=0

while i<3:
    #print("La venta numero",i+1,"es: ",arrayVenta[i])
    sumaDeventas=arrayVenta[i] + sumaDeventas
    #print("La suma de las ventas es:",sumaDeventas)
    i+=1

#Generacion del promedio
promedio=sumaDeventas/3


#Toma de elecciones del promedio
if promedio<2500:
    mensaje="Promedio menor a 2500"
elif promedio >=2500 and promedio <5000:
    mensaje="Promedio Esta en el rango de 2500 y 5000"    
elif promedio >=10000:
    mensaje="Promedio es superior o igual a 10000"

#impresion final
print(mensaje)     
