#---Pedir NUMEROS al usuario
a = float(input("Introduce un numero: "))
b = float(input("Introduce un numero: "))
c = float(input("Introduce un numero: "))
d = float(input("Introduce un numero: "))

#---Imprimir el mayor de los 4 numeros y ordenarlos de menor a mayor
if (a>b):
    a, b = b, a

if (b>c):
    b, c = c, b

if (c>d):
    c, d = d, c

print("El mayor de los cuatro es ", d)
print("El orden de los numeros es: ", a, b, c, d)