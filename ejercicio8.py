tareas = []

def agregar_tarea(nombre):
    tareas.append({"nombre": nombre, "completado": False})

def completar_tarea(nombre):
    for t in tareas:
        if t["nombre"] == nombre:
            t["completado"] = True

def eliminar_tarea(nombre):
    global tareas
    tareas = [t for t in tareas if t["nombre"] != nombre]

# Ejemplo de uso
agregar_tarea("Estudiar Python")
agregar_tarea("Hacer tarea")

completar_tarea("Estudiar Python")
eliminar_tarea("Hacer tarea")

print(tareas)