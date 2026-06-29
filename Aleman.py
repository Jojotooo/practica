usuario = input("eres frecho o gay: ")
clave = "frecholove"

if usuario == "frecho":
    contrasena = input("introduce la contrasena: ")
    if contrasena == clave:
        print("acceso permitido")
    else:
        print("acceso denegado")
