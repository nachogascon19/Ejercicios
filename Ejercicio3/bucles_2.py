# --- contraseña guardada
password = "secreto"
password_entrada = ""

# --- Bucle para pedir la contraseña
# out: contraseña correcta

while password_entrada != password:
    password_entrada = input("Introduzca la contraseña: ")
    if password_entrada != password:
        print("Contraseña incorrecta, intentelo de nuevo")
print("Contraseña correcta. Acceso permitido")
