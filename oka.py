import random  # Módulo para generar números aleatorios

pos = 0  # Posición inicial del jugador (casilla 0)

while True:  # Bucle infinito: el juego sigue hasta que lo detengas manualmente
    # Tirada del dado: un entero entre 1 y 6 inclusive
    dado = random.randint(1, 6)
    print(f"Mi dado es: {dado}")

    # Avanzamos la cantidad que salió en el dado
    pos += dado
    print(f"Estoy en la casilla {pos}")

    # Reglas especiales según la casilla exacta
    if pos == 7:
        print("¡Ganaste un set especial! Avanzás +2.")
        pos += 2
        print(f"Ahora estás en la casilla {pos}")
    elif pos == 10:
        print("¡Caíste en un agujero! Volvés al inicio.")
        pos = 0
        print(f"Ahora estás en la casilla {pos} :(")
        print(f"Ahora estás en la casilla {pos} :(")
    elif pos == 37:
        print("¡Caíste en un agujero! Volvés al inicio.")
        pos = 0
        print(f"Ahora estás en la casilla {pos} :(")
        print(f"Ahora estás en la casilla {pos} :(")
    elif pos == 67:
        print("¡Caíste en la casilla 67! Te vas a la casilla 91.")
        pos = 91
        print(f"Ahora estás en la casilla {pos}")
    elif pos == 100:
        print("¡!Ganaste!! YAYY
        .")
        break


    # Pausa para ver el estado antes del próximo turno
    input("Presioná Enter para seguir...")