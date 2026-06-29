nombreLista=["Maria", "Pepe", "Marta", "Antonio"]

print(nombreLista[3])
print(nombreLista[0:3])

nombreLista.append("Juan")
nombreLista.insert(0,"Ana")
nombreLista.extend(["Sofia", "Luis"])

print(nombreLista[3])
print(nombreLista[0:3])

print(nombreLista.index("Pepe"))

#
print("Pepe" in nombreLista)