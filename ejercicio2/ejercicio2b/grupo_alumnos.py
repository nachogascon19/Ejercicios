# ----Pedir por pantalla los datos
#chico/chica
genero = input("Ingresa tu genero (chica/chico): ")
#nombre
nombre = input("Ingresa tu nombre: ")
nombre_chicas_A = "EHIJKLM"
nombre_chicos_A = "ABCDRFGHRSTUVWXYZ"
# --- Elegir grupo que corresponde
#chica > grupoA(E hasta la M), el resto corresponde al grupo B
#chico > grupoA(A hasta la H, R hasta la Z), el resto al grupo B

if genero.lower() == "chica":
    if nombre[0].upper() in nombre_chicas_A:
        print("Tu grupo es el A")
    else:
        print("Tu grupo es el B")


elif genero.lower() == "chico":
    if nombre[0].upper() in nombre_chicos_A:
        print("Tu grupo es el A")
    else:
        print("Tu grupo es el B")

else:
    print("ERROR: Vuelva a inicializar el programa e introduzca un genero válido")
