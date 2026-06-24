def rot13_debug(texto):
    resultado = ""

    for c in texto:
        print(f"\nProcesando carácter: {c}")

        if 'a' <= c <= 'z':
            print(" - Es una letra minúscula")

            codigo_original = ord(c)
            print(f"   ord(c) = {codigo_original}")

            base = ord('a')
            print(f"   ord('a') = {base}")

            indice = codigo_original - base
            print(f"   indice = ord(c) - ord('a') = {indice}")

            desplazado = indice + 13
            print(f"   indice + 13 = {desplazado}")

            rotado = desplazado % 26
            print(f"   (indice + 13) % 26 = {rotado}")

            codigo_final = rotado + base
            print(f"   codigo_final = rotado + ord('a') = {codigo_final}")

            caracter_final = chr(codigo_final)
            print(f"   chr(codigo_final) = {caracter_final}")

            resultado += caracter_final

        elif 'A' <= c <= 'Z':
            print(" - Es una letra MAYÚSCULA")

            codigo_original = ord(c)
            base = ord('A')

            indice = codigo_original - base
            desplazado = indice + 13
            rotado = desplazado % 26
            codigo_final = rotado + base
            caracter_final = chr(codigo_final)

            resultado += caracter_final

        else:
            print(" - No es letra, se deja igual")
            resultado += c

    print("\nTexto final:", resultado)
    return resultado


# Ejemplo de uso
cadena = input("Introduce un texto: ")
rot13_debug(cadena)
    



