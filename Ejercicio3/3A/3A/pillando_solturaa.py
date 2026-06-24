# --- Encontrar elementos de duplicados de una lista, pasarlos a otra lista y borrarlos de la lista.
lista = [1,2,3,4,5,6,3,8,9,8,10]
print("Lista original:" , lista)
elementos_duplicados = []
elementos_unicos = []
for elemento in lista:
    if lista.count(elemento) > 1:
        if elemento not in elementos_duplicados:
            elementos_duplicados.append(elemento)
    else:
        elementos_unicos.append(elemento)
for elemento in elementos_duplicados:
    lista.remove(elemento)

print("Elementos unicos", elementos_unicos)
print("Elementos duplicados", elementos_duplicados)
print("Lista nueva", lista)
# -- Une dos listas y ordenalas en orden ascendente
lista1 = [3, 4, 1, 5]
lista2 = [6, 2, 7, 8]
lista_combinada = lista1 + lista2
lista_combinada.sort()
print(lista_combinada)
# -- Encuentra el segundo numero mas grande en una lista
numbers = [3,4,1,5,6,2,7,8]
numbers.sort(reverse=True)
print(numbers[1])
# -- Cuenta el nuemro de elementos mas grandes que un determinado numero dado por el usuario (supon una lista numerica)
numeros = [3,4,1,5,6,2,7,1]
numero_objetivo = int(input("Introduce un numero: "))
contador = 0
for num in numeros:
    if num > numero_objetivo:
        contador += 1
print(contador)
# -- Crea un script que dado un numero introducido por le usuario realiza la suma de los numeros que sean divisibles por este numero
numeros1 = [3,4,1,5,6,2,7,1]
divisor = 3
resultado = 0
for num1 in numeros:
    if num1 % divisor == 0:
        resultado +=num1
print(resultado)
# -- Escribeu un script que pida al usuario un numero y dada una lista encuentre el numero mas alto que es inferior al numero introducido o determinado al inicio del programa
numeros2 = [3,4,1,5,6,2,7,8]
numero_objetivo = 4
numeros.sort()
for num2 in numeros:
    if num2 >= numero_objetivo:
        resultado1 = num2
print(resultado1)
# -- Crea un script que extraiga elementos comunes entre dos listas
listaA = [1,2,3,4,5,6]
listaB = [4,5,6,7,8,9]
comunes = []
for elementoA in listaA:
    if elementoA in listaB:
        comunes.append(elementoA)

print("Elementos comunes", comunes)
# -- Crea un script que cuente el numero de apariciones e un elemento de una lista en dicha lista
numeros3 = [23,65,23]
target = 23
print(numeros3.count(target))
for elementos3 in numeros3:
    print("El elemento", {elementos3}, "aparece", {numeros3.count(elementos3)} ,"en la lista")
# -- 