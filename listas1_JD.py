# Crear una lista vacía
numeros = []

# Pedir números al usuario
cantidad = int(input("¿Cuántos números quieres introducir? "))

for i in range(cantidad):
    numero = float(input(f"Introduce el número {i + 1}: "))
    numeros.append(numero)

# Mostrar la lista original
print("\nLista original:", numeros)

# Ordenar de menor a mayor
numeros.sort()
print("De menor a mayor:", numeros)

# Ordenar de mayor a menor
numeros.sort(reverse=True)
print("De mayor a menor:", numeros)
