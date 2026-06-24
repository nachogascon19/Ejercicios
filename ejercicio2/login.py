#----Tenemos la contraseña correcta
key = "micontraseña123"

#--Pedimos al usuario la contraseña
password = input("Introduce la contraseña: ")

#---Comprobamos que el password introducido coincide con nuestra key
if password.lower() == key:
    print("Contraseña correcta. Bienvenido!")
else:
    print("ERROR: La contraseña no es correcta")
    password = input("Introduzca la contraseña de nuevo: ")
    if key == password.lower():
        print("Contraseña correcta. Biemvenido!")
    else: print("ERROR: La contraseña no es correcta")
    print("Cerramos el sistema")
#Si coincide damos la bienvenida, si no, damos un error y pedimos la contraseña de nuevo
## Si esta vex la contraseña coincide damos la bienvenida, si no, damos un mensaje de error y se termina el programa

