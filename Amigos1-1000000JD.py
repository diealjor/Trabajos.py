# Números amigos entre 1 y 1.000.000
# Partimos del código de clase (divisores + amigos con 220 y 284).

import math

LIMITE = 1000000


def divisores(num):
    """Divisores propios de num (todos menos el propio num).
    Mejora respecto a clase: solo recorremos hasta la raíz cuadrada,
    porque si x divide a num, num // x también lo divide."""
    if num < 2:
        return []
    lista = [1]
    for x in range(2, int(math.sqrt(num)) + 1):
        if num % x == 0:
            lista.append(x)
            if x != num // x:
                lista.append(num // x)
    return lista


def amigos(a, b):
    # Igual que en clase
    if sum(divisores(a)) == b and sum(divisores(b)) == a:
        return True
    else:
        return False


# Comprobación de la clase (ojo: en clase estaba num_a = 221, debe ser 220)
num_a = 220
num_b = 284
if amigos(num_a, num_b):
    print(f"{num_a} y {num_b} son amigos")
else:
    print(f"{num_a} y {num_b} no son amigos")


# Para 1.000.000 de números llamar a divisores() en cada uno es muy lento,
# así que calculamos todas las sumas de divisores de golpe (criba):
# cada i se suma a todos sus múltiplos 2i, 3i, 4i...
sumas = [0] * (LIMITE + 1)
for i in range(1, LIMITE // 2 + 1):
    for multiplo in range(2 * i, LIMITE + 1, i):
        sumas[multiplo] += i

# Buscamos las parejas y las guardamos en una lista de tuplas
parejas = []
for a in range(1, LIMITE + 1):
    b = sumas[a]
    # b > a evita repetir la pareja al revés y descarta los números perfectos (a == b)
    if a < b <= LIMITE and sumas[b] == a:
        parejas.append((a, b))

print(f"\nParejas de números amigos entre 1 y {LIMITE}:")
print(parejas)
print(f"Total: {len(parejas)} parejas")

# Comprobamos cada pareja con la función amigos() de clase
for a, b in parejas:
    assert amigos(a, b)
