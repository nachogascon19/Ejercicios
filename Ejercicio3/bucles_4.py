# --- pedir frase y letra
frase = input("Introducir una frase: ")
letra = input("Ingrese una letra: ")
# --- bucle para reccorer la frase y las apariciones de la letra
contador = 0
for caracter in frase:
    if caracter == letra:
        contador = contador + 1 # Podemosp poner tambien contador += 1
print(f"La letra aparece {contador} veces en la")

