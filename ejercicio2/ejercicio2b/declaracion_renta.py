#--- Pedir datos al usuario
#--Edad e ingresos
# Pedir datos al usuario
edad = int(input("Ingresa tu edad: "))
ingresos = float(input("Introduce tu ingreso mensual euros: "))

# Comprobar si debe tributar
if edad > 18 and ingresos > 1000:
    print("Eres susceptible de tributar.")
    renta_anual = ingresos * 12

    if renta_anual < 15000:
        print("Tu tipo impositivo es del 5%")
    elif 15000 <= renta_anual < 25000:
        print("Tu tipo impositivo es del 15%")
    elif 25000 <= renta_anual < 35000:
        print("Tu tipo impositivo es del 20%")
    elif 35000 <= renta_anual < 60000:
        print("Tu tipo impositivo es del 30%")
    else:
        print("El tipo impositivo es del 45%")

else:
    print("No eres susceptible de tributar")


