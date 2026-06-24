# Input Data¡
base_datos1 = [("Juan", "juan@example.com", "555-1234"), ("Maria","maria@example.com", "555-5678"), ("Pedro", "pedro@example.com", "555-9012")]
base_datos2 = [("Juan", "Calle 123", ["Libro1", "Libro2"]), ("Maria", "Calle 456", ["Libro3"]), ("Luis", "Calle 789", ["Libro4"])] 
#Encontrar clientes comunes a las dos bases de datos
nombres1 = set([cliente[0] for cliente in base_datos1]) #Creado conjuntos de nombres
nombres2 = set([cliente[0] for cliente in base_datos2])

nombres_comunes = nombres1.intersection(nombres2)
print(nombres_comunes)
#Crear lista de tuplas con los clientes comunes
clientes_comunes = []
for cliente1 in base_datos1:
    if cliente1[0] in nombres_comunes:
        for cliente2 in base_datos2:
            if cliente2[0] == cliente1[0]:
                clientes_comunes.append((cliente1[0], cliente1[1], cliente1[2], cliente2[0], cliente2[1], cliente2[2]))
                break
print(clientes_comunes)