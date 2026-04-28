estudiantes = [
    {"nombre": "Juan", "notas": [12, 14, 10]},
    {"nombre": "Ana", "notas": [18, 17, 19]},
    {"nombre": "Luis", "notas": [8, 9, 10]},
]

for e in estudiantes:
    promedio = sum(e["notas"]) / len(e["notas"])
    
    if promedio >= 11:
        if promedio >= 17:
            mencion = "Excelente"
        elif promedio >= 14:
            mencion = "Bueno"
        else:
            mencion = "Suficiente"
        
        print(f"{e['nombre']} aprobó con {promedio:.2f} - {mencion}")