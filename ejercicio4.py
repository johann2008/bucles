def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

inicio = int(input("Ingresa el número inicial: "))
fin = int(input("Ingresa el número final: "))

print("Números primos en el rango:")

for i in range(inicio, fin + 1):
    if es_primo(i):
        print(i, end=" ")