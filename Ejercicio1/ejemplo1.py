#--- Pedir al usuario que introduzca su nombre---
nombre = input("Introduce tu nombre ")

#----Nombre del administrador--
administrador = "alejandro"
#---Comprobar si ese nombre es igual que el del administrador---
if nombre.lower() == administrador:  # Case insensitive
    print("Bienvenido, ", nombre, "!")
else:
    print("Bienvenido invitado")