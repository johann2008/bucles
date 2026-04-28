productos = [
    {"nombre": "Arroz", "categoria": "Alimentos", "precio": 3.5},
    {"nombre": "Leche", "categoria": "Alimentos", "precio": 4.0},
    {"nombre": "Laptop", "categoria": "Tecnologia", "precio": 2500},
    {"nombre": "Mouse", "categoria": "Tecnologia", "precio": 50},
]

categoria_buscar = input("Ingresa la categoría: ")

filtrados = [p for p in productos if p["categoria"].lower() == categoria_buscar.lower()]

ordenados = sorted(filtrados, key=lambda x: x["precio"])

for p in ordenados:
    print(f"{p['nombre']} - S/ {p['precio']}")