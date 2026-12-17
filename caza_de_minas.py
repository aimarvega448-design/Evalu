import random


def crear_tablero():
    """Crea el tablero visible: 9 casillas cubiertas con '?'."""
    return ["?" for _ in range(9)]


def colocar_minas(cantidad):
    """Elige al azar las posiciones (0 a 8) donde hay minas."""
    return random.sample(range(9), cantidad)


def mostrar_tablero(tablero):
    """Muestra el tablero en formato 3x3."""
    print()
    print(f" {tablero[0]} | {tablero[1]} | {tablero[2]}")
    print("---+---+---")
    print(f" {tablero[3]} | {tablero[4]} | {tablero[5]}")
    print("---+---+---")
    print(f" {tablero[6]} | {tablero[7]} | {tablero[8]}")
    print()


def validar_jugada(pos, tablero):
    """Valida que pos esté en rango y que la casilla siga cubierta."""
    if pos < 0 or pos > 8:
        return False
    if tablero[pos] != "?":
        return False
    return True


def pedir_jugada(jugador, tablero):
    """Pide una casilla (1-9) hasta recibir una válida."""
    while True:
        try:
            pos = int(input(f"{jugador['nombre']}, elige casilla (1-9): ")) - 1
            if validar_jugada(pos, tablero):
                return pos
            else:
                print("Casilla inválida o ya destapada. Intenta de nuevo.")
        except ValueError:
            print("Debes escribir un número entre 1 y 9.")


def hay_mina(pos, minas):
    """Retorna True si la posición está en la lista de minas."""
    return pos in minas


def destapar(tablero, minas, pos, jugador):
    """Destapa la casilla, la registra y suma punto si es segura."""
    jugador["movimientos"].append(pos)
    if hay_mina(pos, minas):
        tablero[pos] = "*"
    else:
        tablero[pos] = "."
        jugador["puntos"] += 1


def quedan_seguras(tablero, minas):
    """True si todavía hay casillas seguras sin destapar."""
    return tablero.count("?") > len(minas)


def cambiar_turno(turno_actual, jugador1, jugador2):
    """Retorna el jugador que no tiene el turno."""
    if turno_actual == jugador1:
        return jugador2
    else:
        return jugador1


def jugar_caza_minas():
    tablero = crear_tablero()
    minas = colocar_minas(2)

    jugador1 = {"nombre": "Jugador 1", "puntos": 0, "movimientos": []}
    jugador2 = {"nombre": "Jugador 2", "puntos": 0, "movimientos": []}
    turno_actual = jugador1

    print("=== CAZA DE MINAS 3x3 ===")
    print("Hay 2 minas escondidas. ¡No las pises!")
    mostrar_tablero(tablero)

    while True:
        pos = pedir_jugada(turno_actual, tablero)
        destapar(tablero, minas, pos, turno_actual)
        mostrar_tablero(tablero)

        if hay_mina(pos, minas):
            ganador = cambiar_turno(turno_actual, jugador1, jugador2)
            print(f"¡BOOM! {turno_actual['nombre']} pisó una mina.")
            print(f"¡{ganador['nombre']} gana!")
            break

        if not quedan_seguras(tablero, minas):
            print("Se destaparon todas las casillas seguras. ¡Empate!")
            break

        turno_actual = cambiar_turno(turno_actual, jugador1, jugador2)

    print("\\n--- Resumen de la partida ---")
    print("Jugador 1:", jugador1)
    print("Jugador 2:", jugador2)


if __name__ == "__main__":
    jugar_caza_minas()
