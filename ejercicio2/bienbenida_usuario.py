#--- Pedir nombre por pantalla---
nombre = input("Introduce tu nombre de usuario")

#Solucionar nombre mal escrito por el usuario
nombre =nombre.replace(".","")
nombre =nombre.replace("#","")
#---Variables con nombres de los usuarios
usuario_1 = "alejandro"
usuario_2 = "naomi"
usuario_3 = "sergio"

#---Comprobar si el nombre coincide con el de usuario
if nombre.lower() == usuario_1 or nombre.lower() == usuario_2 or nombre.lower() == usuario_3:
    print("Bienbenido ", nombre.title(),)
else:
    print("Bienvenido usuario invitado!")
#Si coincide damos bienbenida al usuario
#Si no damos bienvenida generica
