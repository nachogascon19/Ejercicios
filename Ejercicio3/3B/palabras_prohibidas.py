# -- Crear lista de palabras aleatorias y otras letras prohibidas
# --- lista de palabras filtradas
palabras_aleatorias = ["casa", "perro", "gato", "libro", "raton"]
letras_prohibidas = ["a","u"]
lista_filtradas = []
# ---Bucle para recorrer la lista de palabras
for palabra in palabras_aleatorias:
	incluir = True
	for letra_prohibidas in letras_prohibidas:
			if letra_prohibidas in palabra:
				incluir = False         
	if incluir:
		lista_filtradas.append(palabra)

print("Lista original: ",palabras_aleatorias)
print("Letras prohibidas: ",letras_prohibidas)
print("Lista filtrada: ",lista_filtradas)