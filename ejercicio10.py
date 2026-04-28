nombres = ["Ana", "Alberto", "Bruno", "Brenda", "Carlos"]

agrupados = {}

for nombre in nombres:
    letra = nombre[0].upper()
    
    if letra not in agrupados:
        agrupados[letra] = []
    
    agrupados[letra].append(nombre)

print(agrupados)