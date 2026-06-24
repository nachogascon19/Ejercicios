#----Pedir tres numeros
x = float(input("Introduce el primer numero: "))
y = float(input("Introduce el segundo numero: "))
z = float(input("Introduce el tercer numero: "))
#---Comprobar si alguno de ellos es la suma de los otros dos
#Si es cierto imprimir True y si es falso imprimir False
if (x==y+z):
    print("El primero es la suma de los otros dos")
elif (y==x+z):
    print("El segundo es la suma de los otros dos")
elif (z==x+y):
    print("El tercero es la suma de los otros dos")
else: 
    print("Ninguno es la suma de los otros dos numeros")



