#----Pedir nombre del usuario----
#print("Como te llamas?")
#nombre = input()
nombre = input ("Como te llamas? ")

#--- Reformatear el nombre-----
nombre = nombre.replace(".", "")
#----Escribimos mensaje en una variable---
mensaje = "Hola, " + nombre.title() + ", estas usando python!"
#---Imprimimos el mensaje por pantalla---
print(mensaje)