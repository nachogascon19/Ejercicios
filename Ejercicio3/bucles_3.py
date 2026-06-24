# ----Pedir palabra al usuario
word = input("Ingrese una palabra: ")

# -- Bucle que recorra el string de atras en adelante la palabra introducida
for i in range(len(word) -1, -1, -1):
    print(word[i])
# Imprimir cada letra


