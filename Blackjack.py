import random

# ---------- DÍA 1: variables, input y print ----------
nombre = input("Tu nombre: ")
print("=== BLACKJACK 21 ===")
print("Bienvenido", nombre)
print("Acércate a 21 sin pasarte. El crupier pide cartas hasta llegar a 17.")

# ---------- DÍA 2: listas, random y funciones ----------
# valores: valores posibles de una carta (el 10 aparece 4 veces: 10, J, Q, K; el 11 es el As)
valores = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]


def puntos(mano):
    total = sum(mano)          # total: suma de todas las cartas
    ases = mano.count(11)      # ases: cuántos Ases (11) hay en la mano
    while total > 21 and ases > 0:
        total -= 10            # un As pasa de valer 11 a valer 1
        ases -= 1
    return total


# mano: cartas del jugador; crupier: cartas del crupier (dos cada uno al inicio)
mano = [random.choice(valores), random.choice(valores)]
crupier = [random.choice(valores), random.choice(valores)]

print("Crupier muestra:", crupier[0])

# Turno del jugador
while puntos(mano) < 21:
    print("Tus cartas:", mano, "| Puntos:", puntos(mano))
    opcion = input("1. Pedir / 2. Plantarse: ")   # opcion: lo que elige el jugador

    if opcion == "1":
        carta = random.choice(valores)             # carta: la carta nueva
        print("Salió un", carta)
        mano.append(carta)
    elif opcion == "2":
        break
    else:
        print("Opción inválida")

# ---------- DÍA 3: crupier, resultado ----------
# Turno del crupier (solo juega si el jugador no se pasó)
if puntos(mano) <= 21:
    while puntos(crupier) < 17:
        crupier.append(random.choice(valores))

j = puntos(mano)       # j: puntos finales del jugador
c = puntos(crupier)    # c: puntos finales del crupier

print("Tus cartas:", mano, "| Puntos:", j)
print("Crupier:", crupier, "| Puntos:", c)

if j > 21:
    print("Te pasaste. Perdiste")
elif c > 21 or j > c:
    print("Ganaste")
elif j == c:
    print("Empate")
else:
    print("Perdiste")
