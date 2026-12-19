"""Genera lecturas simuladas de sensores de piscinas camaroneras.

Es una Acción (usa random y escribe archivos), por eso vive fuera del núcleo.
Uso:  python -m data.generador
"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

PISCINAS = ("P1", "P2", "P3", "P4")
LECTURAS_POR_PISCINA = 12_500  # 4 x 12.500 = 50.000
ENCABEZADO = ("timestamp", "sensor_id", "piscina", "temperatura", "salinidad", "ph", "oxigeno")


def generar(piscina: str, n: int, archivo: Path, semilla: int = 42) -> None:
    rnd = random.Random(f"{semilla}-{piscina}")
    inicio = datetime(2026, 12, 1, 0, 0)
    with archivo.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(ENCABEZADO)
        for i in range(n):
            fila = [
                (inicio + timedelta(minutes=5 * i)).isoformat(),
                f"S-{piscina}",
                piscina,
                round(rnd.gauss(28, 1.5), 1),
                round(rnd.gauss(20, 3), 1),
                round(rnd.gauss(7.8, 0.3), 2),
                round(rnd.gauss(5, 0.9), 2),
            ]
            r = rnd.random()
            if r < 0.01:
                fila[4] = ""        # campo vacío -> Option
            elif r < 0.02:
                fila[3] = "abc"     # texto basura -> Result (ErrorParseo)
            elif r < 0.03:
                fila[6] = -1.0      # valor imposible -> Result (ErrorFisico)
            w.writerow(fila)


if __name__ == "__main__":
    carpeta = Path(__file__).parent
    for p in PISCINAS:
        generar(p, LECTURAS_POR_PISCINA, carpeta / f"piscina_{p}.csv")
    print(f"Generadas {len(PISCINAS) * LECTURAS_POR_PISCINA} lecturas en {carpeta}")
