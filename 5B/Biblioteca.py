# Input data
lista_libros = [("El aleph", "Jorge Luis Borges"), ('Cien años de soledad', "Garbriel Garcia Márquez"), ("La ciudad y los perros", "Mario Vargas Llosa")]

titulos_y_apellidos = []
for tupla in lista_libros:
    titulo, autor = tupla
    apellido = autor.split()[-1]
    
    titulos_y_apellidos.append((titulo, apellido))

print(titulos_y_apellidos)
