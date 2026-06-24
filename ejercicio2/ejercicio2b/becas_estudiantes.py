# --- Pedir datos al usuario
nombre = input("Introduce tu nombre: ")
edad = int(input("Ingresa tu edad: "))
nota_media = float(input("Introduce tu nota media: "))
# -- Comprobar si cumple las condiciones 
# nota media > 8 + edad 17 -21
if nota_media >= 8 and 17 <= edad <= 21:
    #Imprimiremos que la condicion se cumple
    print(nombre,"puede obtar a la beca")
else:
    print(nombre,"no puede obtar a la beca")
     #Si no se cumple tambien se imprime
# -- Si puede acceder a la beca o no

