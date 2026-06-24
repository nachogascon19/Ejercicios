# diccionario base de datos
tareas = {}
#Agregar tares nuevas
tareas["Tarea1"] = {"descripcion": "Realizar analisis de requisitos" , "Responsable": "Juan"}
tareas["Tarea2"] = {"descripcion": "Desarrolar la funcionalidad principal" , "Responsable": "Marta"}
tareas["Tarea3"] = {"descripcion": "Realizar validacion de procesos" , "Responsable": "Jacobo"}
#Asignar responsables a las tareas existentes
tareas["Tarea1"] ["Responsable"] = "Elena"
tareas["Tarea3"] ["Responsable"] = "Maria"
#Actualizar las descripciones de las tareas
tareas["Tarea2"] ["descripcion"] = "Realizar test de hiperparametros"
#Mostrar la lista completa de tareas y respnsables
print("Lista de Tareas y Responsables:")
for tarea, detalles in tareas.items():
    print(tarea)
    print("Descripcion:", detalles["descripcion"])
    print("Responsable:", detalles["Responsable"])
    print()