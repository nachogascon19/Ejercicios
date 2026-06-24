# --- Pedir al usuario el tipo de hamburguesa
hamburguesa = input("Que tipo de hamburguesa quieres? (clasica o vegana): ")
# --- Comprobamos que hamburguesa ha pedido el usuario
# Si ha elegido la clasica
if hamburguesa.lower() == "clasica":
    ## Ofrecemos la opción de elegir un ingrediente extra: queso, bacon o huevo
    ingrediente_extra = input("Los ingredientes extra disponibles son: queso, bacon y huevo. Elige 1 ingrediente extra: ")
    if ingrediente_extra.lower() == "queso":
        print("Has elegido una hamburguesa clasica con queso idiazabal")
    elif ingrediente_extra.lower() == "bacon":
        print("Has elegido una hamburguesa clasica con bacon")
    elif ingrediente_extra.lower() == "huevo":
        print("Has elegido una hamburguesa clasica con huevo")
    else:
        print("El ingrediente seleccionado no esta disponible")
#Si ha elegido la vegana
elif hamburguesa.lower() == "vegana":
## Ofrecemos la opción de elegir un ingrediente extra: Tofu, Cebolla caramelizada
    ingrediente_extra = input("Los ingredientes extra disponibles son: tofu y cebolla caramelizada. Elige 1 ingrediente extra: ")
    if ingrediente_extra.lower() == "tofu":
        print("Has elegido una hamburguesa vegana con tofu")
    elif ingrediente_extra.lower() == "cebolla caramelizada":
        print("Has elegido una hamburguesa vegana con cebolla caramelizada")
    else:
        print("El ingrediente seleccionado no esta disponible")
##Si no elige ninguna de las dos, entonces imprimiremos un mensage de ERROR
else:
    print("ERROR: Ese tipo de hamburguesa no esta disponible. Por favor vuelve a iniciar tu pedido.")