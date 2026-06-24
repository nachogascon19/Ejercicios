
estudiantes = ["Juan", "Maria", "Pedro"]
# Nuestra base de datos
database = [["Juan", [6.4, 7.0, 9.1]], 
            ["Maria", [8.2, 9.8, 6.5]], 
            ["Pedro", [7.1, 8.4, 5.2]]
            ]
# ---- Calcular la nota media de cada estudiante
sum_media = 0
for data in database:
    #Extraemos el nombre del estudiante 
    nombre = data[0]
    #Extraemos la lista de notas
    notas = data[1]
    #Calculamos la media del estudiante
    #Sumo todas las notas
    print(nombre)
    print("Las notas son: ", notas)
    suma_notas = 0
    for nota in notas:
        suma_notas = suma_notas + nota
    media = suma_notas / len(notas)
    print(f"La media de {nombre} es {media :.2f}")
    # --- Calcula la nota media de toda la clase
    sum_media = sum_media + media
    media_clase = sum_media /len(database)
print("Media de la clase: ", media_clase)


