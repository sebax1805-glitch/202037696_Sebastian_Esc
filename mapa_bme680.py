"""Tarea 3: mapa de registros del BME680 y consulta segura."""

MAX_INTENTOS = 3

mapa_bme680 = {
    "0x60": {
        "register_name": "Configuración de Filtro",
        "status": True,
        "calib_val": 14,
        "limit": 100,
    },
    "0x61": {
        "register_name": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "register_name": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

indice_nombres = {
    datos["register_name"].casefold(): direccion
    for direccion, datos in mapa_bme680.items()
}


def consultar_registro(entrada):
    """Busca por dirección o nombre; sin KeyError."""
    consulta = entrada.strip().casefold()
    if consulta.startswith("0x"):
        direccion = consulta
    else:
        direccion = indice_nombres.get(consulta)
    return mapa_bme680.get(direccion) if direccion else None


def main():
    print("CONSULTA DE REGISTROS BME680 — escriba 'salir' para terminar")
    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input(
            f"Intento {intento}/{MAX_INTENTOS}. Dirección o nombre: ")
        if entrada.strip().casefold() == "salir":
            print("Consulta finalizada por el usuario.")
            return

        registro = consultar_registro(entrada)
        if registro is None:
            print("Error controlado: registro no encontrado.\n")
            continue

        activo = registro.get("status", False)
        estado = "Activo" if activo else "Inactivo"
        print("\nREGISTRO ENCONTRADO")
        print(f"Nombre:      {registro.get('register_name', 'No disponible')}")
        print(f"Estado:      {estado}")
        print(f"Calibración: {registro.get('calib_val', 'No disponible')}")
        print(f"Límite:      {registro.get('limit', 'No disponible')}")
        return
    print("Se alcanzó el máximo de intentos. "
          "Programa finalizado de forma segura.")


if __name__ == "__main__":
    main()
