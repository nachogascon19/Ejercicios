palabras_aleatorias = ["casa", "perro", "gato", "libro", "raton"]
letras_prohibidas = ["a","o","r"]
lista_filtradas = []

for palabra in palabras_aleatorias:
    incluir = True
    for letras_prohibidas in letras_prohibidas:
        if letras_prohibidas in palabra:
            incluir = False
    if incluir:
        lista_filtradas.append(palabra)
print("Lista original: ",palabras_aleatorias)
print("Letras prohibidas: ",letras_prohibidas)
print("Lista filtrada: ",lista_filtradas)