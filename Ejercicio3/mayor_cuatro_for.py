# ---- Inicializar una lista de numeros
lista_numeros = []


# --- Crear un bucle para ir pidiendo los numeros
# ---- y añadiendolos a la lista
for i in range (4):
    #Pido el numero
    numero = input("Introduce un numero: ")
    #Lo convierto en entero
    numero = int(numero)
    #Lo añado a la lista de numeros
    lista_numeros.append(numero)

# Output: lista con cuatro numeros
#print(lista_numeros)
# --- Imprimir el numero mayor de la lista
print("El numero mas alto es ", max(lista_numeros))
# --- imprimir la lista ordenada
print("Los numeros introducidos en orden ascendente son ", sorted(lista_numeros))
