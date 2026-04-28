palabras = ["python", "codigo", "programacion", "chatgpt", "datos"]

# Array original
print("Original:", palabras)

# Invertido
invertido = palabras[::-1]
print("Invertido:", invertido)

# Mayúsculas si tiene más de 5 letras
modificado = [p.upper() if len(p) > 5 else p for p in palabras]
print("Modificado:", modificado)