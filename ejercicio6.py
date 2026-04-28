temperaturas = [22, 24, 21, 23, 25, 26, 20, 19, 27, 28]

promedio = sum(temperaturas) / len(temperaturas)

mayores = [t for t in temperaturas if t > promedio]

print("Promedio:", promedio)
print("Temperaturas mayores al promedio:", mayores)
print("Mínimo:", min(temperaturas))
print("Máximo:", max(temperaturas))