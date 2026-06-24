# ---- crear lista
frutas = ["manzana", "platano", "cereza", "pera", "higo", "frambuesa", "fresa"]
# ---- Longitud de la lista
print(len(frutas))
# --- acceder al objeto 3 de la lista
print(frutas[2])
# --- Modificar el segundo objeto
frutas[1]="mora"
# --- Añade el string mango al final de la lista
frutas.append("mango")
# --- Añade Uva al comienzo de la lista
frutas.insert(0, "uva")
print(frutas)
# --- Recorrer lista, imprimir cada fruta
for i in range(0,len(frutas)):
    print(frutas[i])
# --- Elimina el ultimo elemento de  la lista y guardarlo
ultima_fruta = frutas.pop()
print(ultima_fruta)
print(frutas)
# --- Modifica para que imprima la longitud de cada nombre de fruta
for fruta in frutas:
    print(f"fruta {fruta}. Longitud {len(fruta)}")
# --- Imprimir nombres de mas de 5 caracteres
for fruta in frutas:
    if len(fruta) > 5:
        print(fruta)
# -- Borrar string cereza 
frutas.remove("cereza")
print(frutas)
# --- Vaciar la lista con "clear"
frutas.clear()
print(frutas)
