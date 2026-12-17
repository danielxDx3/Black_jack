# Blackjack en consola para principiantes (Python 3)
import random

print("=== BLACKJACK 21 ===")
print("Supera al crupier sin pasar de 21. Puedes pedir una sola carta extra.")

# Día 1. Sumamos las cartas iniciales.
carta1 = 10
carta2 = 6
total = carta1 + carta2
crupier = 17

print("El crupier tiene", crupier, "puntos.")
print("Tus cartas son", carta1, "y", carta2)
print("Tienes", total, "puntos.")

# Día 2. El jugador decide si pide una carta o se planta.
opcion = input("¿Otra carta? (s/n) ").strip().lower()

# Repetimos la pregunta si la respuesta no es válida.
while opcion not in ("s", "n"):
    opcion = input("Escribe s para pedir o n para plantarte: ").strip().lower()

if opcion == "s":
    carta = random.randint(2, 10)
    print("Salió un", carta)
    total = total + carta
else:
    print("Te plantaste.")

# Día 3. Primero comprobamos si el jugador se pasó de 21.
print("Total:", total)
if total > 21:
    print("Te pasaste. Perdiste")
elif total > crupier:
    print("Ganaste")
elif total == crupier:
    print("Empate")
else:
    print("Perdiste")
