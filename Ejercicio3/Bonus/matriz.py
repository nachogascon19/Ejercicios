#---- Definir la lista de listas M
M = [[2,5,3],[6,7,8],[7,5,8]]

#--Verificar si M es una matriz
n_columnas = len(M[0])
n_filas = len(M)
es_matriz = True
# recorrer todas las listas dentro de M(Todas las filas)
for i in range(0,n_filas):
    if len(M[i]) != n_columnas:
        es_matriz = False
        break

print(es_matriz)