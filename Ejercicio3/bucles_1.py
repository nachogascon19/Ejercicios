# --- Pedir al usuario un numero
num = int(input("Introduzca la anchura central(numero entero): "))

# --- Bucle ascendente de 1 hasta 6(que es 5)
for i in range(1, num + 1):
    print("*" * i + " " * (num - i))#(La estrella por 1, mas el espacio por el numero que introduzcamos menos 1 igual x y asi hasta que termine)
# --- Bucle descendente
for i in range(num -1,0,-1):
    print("*" * i + " " * (num - i))

