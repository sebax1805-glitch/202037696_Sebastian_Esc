"""Tarea 2: lazo de control del tanque (Escenario 3, sensor Microsonic)."""

NIVEL_INICIAL = 10  # valor inicial del tanque (%)
LIMITE_CICLOS = 60  # guarda anti bucle infinito


def simular_lazo(nivel=NIVEL_INICIAL, limite=LIMITE_CICLOS):
    """Simula el lazo de control y retorna el nivel final del tanque."""
    monitoreo = True
    iteracion = 0
    while monitoreo and iteracion < limite:
        iteracion += 1
        print(f"[Lectura {iteracion}] Nivel: {nivel}%")
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif nivel >= 15 and nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4
    if monitoreo:
        print(">> Limite de ciclos alcanzado. Lazo detenido por guarda "
              "de seguridad.")
    else:
        print(">> Interrupcion de falla disparada. Lazo detenido.")
    return nivel


if __name__ == "__main__":
    simular_lazo()
