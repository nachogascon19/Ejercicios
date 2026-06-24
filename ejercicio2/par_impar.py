#----Pedir un numero al usuario
numero = input("Introduzca un numero: ")#Es un string y debemos hacer un calculo
numero = int(numero)# Esto es un entero
#---Comprobar si el numero es par o impar
#Si es multiplo de 2 sera par, si no sera impar
if numero % 2 == 0:
    print("El numero ", numero, "es par")
else:
    print("El numero", numero, "es impar")

