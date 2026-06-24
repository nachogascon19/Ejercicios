#Datos de entrada
red_social = [("Juan", ["Maria", "Pedro","Luis"]), ("Maria", ["Juan", "Pedro", "Juan"]), ("Pedro", ["Juan", "Maria"]), ("Luis", ["Juan"])]
#Eliminar las cuentas duplicadas en amigos

#for i in range(len(red_social)):
 #   usuario = red_social[i][0]
  #  amigos = red_social[i][1]
   # print(usuario, amigos)
red_social_sin_duplicados = []
for usuario, amigos in red_social:
    amigos_sin_duplicados = list(set(amigos))
    red_social_sin_duplicados.append((usuario,amigos_sin_duplicados))

print(tuple(red_social_sin_duplicados))
#Contar el numero de amigos de cada usuario
amigos_por_usuario = []
for usuario, amigos in red_social_sin_duplicados:
    amigos_por_usuario.append((usuario, len(amigos)))

amigos_por_usuario = tuple(amigos_por_usuario)
print(amigos_por_usuario)

#Obtener el usuario con mas amigos
lista_usuarios = [tupla[0] for tupla in amigos_por_usuario]
numero_amigos = [tupla[1] for tupla in amigos_por_usuario]


indice_con_mas_amigos = numero_amigos.index(max(numero_amigos))
usuario_con_mas_amigos = lista_usuarios[indice_con_mas_amigos]
print(usuario_con_mas_amigos)
#Output: Tupla de tuplas con --- usuario, numero de amigos
#Output: Usuario con mas amigos