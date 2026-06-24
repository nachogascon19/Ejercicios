def rot13(texto):
    resultado = ""

    for c in texto:
        # Letras minúsculas
        if 'a' <= c <= 'z':
            resultado += chr((ord(c) - ord('a') + 13) % 26 + ord('a'))
        # Letras mayúsculas
        elif 'A' <= c <= 'Z':
            resultado += chr((ord(c) - ord('A') + 13) % 26 + ord('A'))
        # Otros caracteres sin cambio
        else:
            resultado += c

    return resultado

# Ejemplo de uso
cadena = input("Introduce un texto: ")
print(rot13(cadena))