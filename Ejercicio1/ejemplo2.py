#---Pedir un numero al usuario---
numero = input("Introduce un numero entero: ")
numero = int(numero)

#---Comprobar que el numero sea multiplo de 3---
if numero % 3 == 0:
    print("Este numero es un multiplo de 3")
else:
    print("Este numero no es un multiplo de 3")