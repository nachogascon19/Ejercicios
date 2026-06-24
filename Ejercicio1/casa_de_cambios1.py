# ---Pedir al usuario que ingrese la cantidad en EUR----
euros = input("Ingresa la cantidad de euros que deseas convertir: ") #Tipo string

#----Convertir la cantidad ingresada a un float----
euros = float(euros)

#--- Convertir la cantidad de EUR a USD -----
dolares = euros * 1.2

#---Convertir el resultado de la conversion---
print(euros, "euros son", dolares, "dolares")