#---Pedir contraseña al usuario
password = input("Introduce la contraseña ")

#---Comprobar si cumple los requisitos para ser segura
#Debe tener una vocal(a,e,o)
#Debe tener un simbola especial(*,#)
if ("a" in password or "e" in password or "o" in password) and ("*" in password or "#" in password):
    print("La contraseña es segura")
else:
    print("Contraseña no es segura")
