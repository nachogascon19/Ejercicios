#---Pedir dos numero al usuario
n = float(input("Introduce el dividendo: "))
m = float(input("Introduce el divisor: "))

#---Comprobar si el divisor es cero
#Si no es cero realizamos division, si es cero imprimimos un error
if m == 0.0:
    print("ERROR: No se puede dividir por 0")
else:
    division = n/m
    print("El resultado de dividir", n, "entre", m, "es", division)
