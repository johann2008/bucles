n = int(input("Ingresa un número N: "))

suma = 0
multiplos = []

for i in range(1, n + 1):
    if i % 3 == 0 or i % 5 == 0:
        suma += i
        multiplos.append(i)

print("Múltiplos encontrados:", multiplos)
print("Suma total:", suma)