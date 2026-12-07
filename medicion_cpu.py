"""Medicion de tiempo de CPU: version inicial vs version optimizada."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from diccionarios.mapa_bme680 import indice_nombres, mapa_bme680  # noqa: E402

REPETICIONES = 5
NUM_CONSULTAS = 100_000
NUM_CICLOS = 100_000
NOMBRES = ["control de gas", "datos de humedad", "configuración de filtro"]


def consulta_inicial(consultas):
    """Busqueda lineal: recorre el mapa y compara nombres en cada consulta."""
    encontrados = 0
    for consulta in consultas:
        for datos in mapa_bme680.values():
            if datos["register_name"].casefold() == consulta.casefold():
                encontrados = encontrados + 1
    return encontrados


def consulta_optimizada(consultas):
    """Busqueda por indice precalculado (diccionario nombre -> direccion)."""
    encontrados = 0
    for consulta in consultas:
        if consulta in indice_nombres:
            encontrados += 1
    return encontrados


def lazo_inicial(ciclos):
    """Lazo de control que formatea un mensaje de texto en cada ciclo."""
    nivel = 10
    mensajes = []
    for iteracion in range(1, ciclos + 1):
        mensajes.append(f"[Lectura {iteracion}] Nivel: {nivel}%")
        if nivel < 15:
            mensajes.append("Bomba encendida")
            nivel = nivel + 5
        elif nivel >= 15 and nivel <= 85:
            mensajes.append("Operacion normal")
            nivel = nivel + 2
        else:
            mensajes.append("Bomba apagada")
            nivel = nivel - 4
    return (mensajes.count("Bomba encendida"),
            mensajes.count("Operacion normal"),
            mensajes.count("Bomba apagada"))


def lazo_optimizado(ciclos):
    """Mismo lazo, pero con contadores y sin formatear texto por ciclo."""
    nivel = 10
    encendida = normal = apagada = 0
    for _ in range(ciclos):
        if nivel < 15:
            encendida += 1
            nivel += 5
        elif nivel <= 85:
            normal += 1
            nivel += 2
        else:
            apagada += 1
            nivel -= 4
    return encendida, normal, apagada


def medir(funcion, argumento):
    """Retorna (tiempo_cpu_promedio, resultado) con time.process_time()."""
    tiempos = []
    for _ in range(REPETICIONES):
        inicio = time.process_time()
        resultado = funcion(argumento)
        fin = time.process_time()
        tiempos.append(fin - inicio)
    return sum(tiempos) / len(tiempos), resultado


def main():
    consultas = [NOMBRES[i % 3] for i in range(NUM_CONSULTAS)]
    pruebas = [
        ("Consulta de registros", consulta_inicial, consulta_optimizada,
         consultas),
        ("Lazo de control", lazo_inicial, lazo_optimizado, NUM_CICLOS),
    ]
    for nombre, inicial, optimizada, datos in pruebas:
        t_ini, r_ini = medir(inicial, datos)
        t_opt, r_opt = medir(optimizada, datos)
        mejora = (t_ini - t_opt) / t_ini * 100
        print(f"{nombre}: inicial={t_ini:.4f} s | optimizada={t_opt:.4f} s"
              f" | mejora={mejora:.1f} % | iguales={r_ini == r_opt}")


if __name__ == "__main__":
    main()
