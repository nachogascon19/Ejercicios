# ---Pedir al usuario que ingrese la cantidad en EUR----
euros = input("Ingresa la cantidad de euros que deseas convertir: ") #Tipo string

#----Convertir la cantidad ingresada a un float----
euros = float(euros)

#--- Convertir la cantidad de EUR a USD -----
dolares = euros * 1.2

#----Calculamos la cantidad que se queda la casa de cambios---
tasas_gestion = dolares * 0.1

#----Calcular la tasa de dolares que recibe el usuario---
dolares_recibidos = dolares - tasas_gestion

#---Imprimimos el desglose de la operacion---
print("Monto ingresado: ", euros, "euros")
print("Cambio en dolares: ", dolares, "dolares")
print("Tasa de gestion: ", tasas_gestion, "dolares")
print ("Monto recibido: ", dolares_recibidos, "dolares")