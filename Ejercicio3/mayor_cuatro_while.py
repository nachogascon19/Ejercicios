# ---- Inicializar una lista de numeros
lista_numeros = []
terminado = False
# --- Crear un bucle para ir pidiendo los numeros
# ---- y añadiendolos a la lista
while terminado == False:
    numero = input("Introduce un numero: ")
    if numero.isnumeric() == False:
        print("No ha introducido un numero, intentelo de nuevo")
        continue
    numero = int(numero)
    lista_numeros.append(numero)
    
    if len(lista_numeros) == 4:
        terminado = True

# Output: lista con cuatro numeros
#print(lista_numeros)
# --- Imprimir el numero mayor de la lista
print("El numero mayor es ", max(lista_numeros))
# --- imprimir la lista ordenada
print("Los numeros en orden ascendente son ", sorted(lista_numeros))
