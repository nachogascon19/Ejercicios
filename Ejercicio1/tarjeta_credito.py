#------Pedir al usuario que ingrese el numero de tarjeta---
num_tarjeta = input("Ingresa tu numero de tarjeta ")

#---Determinar la longitud del numero de la tarjeta---
longitud = len(num_tarjeta)
print("x" * (longitud-4) + num_tarjeta[longitud-4:longitud])

