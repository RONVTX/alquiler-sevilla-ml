"""Genera un dataset SINTETICO para probar el pipeline (no son datos reales)."""
import numpy as np
import pandas as pd
from pathlib import Path

def main(n=1000, seed=42, out="data/raw/alquileres.csv"):
    rng = np.random.default_rng(seed)
    barrios = {"Nervion": 1.25, "Triana": 1.3, "Centro": 1.4, "Macarena": 0.95, "Sevilla Este": 0.85, "Bellavista": 0.9}
    b = rng.choice(list(barrios), n)
    sup = rng.integers(35, 160, n)
    hab = np.clip((sup // 30) + rng.integers(-1, 2, n), 1, 5)
    banos = np.clip(hab // 2 + 1, 1, 3)
    planta = rng.integers(0, 8, n)
    antig = rng.integers(0, 60, n)
    asc = rng.integers(0, 2, n)
    amu = rng.integers(0, 2, n)
    base = 6.5 * sup * np.array([barrios[x] for x in b]) + 25 * asc + 40 * amu - 1.5 * antig + 5 * planta
    precio = np.round(base + rng.normal(0, 40, n), 0)
    df = pd.DataFrame(dict(superficie_m2=sup, habitaciones=hab, banos=banos, barrio=b, planta=planta,
                           antiguedad=antig, ascensor=asc, amueblado=amu, precio=precio))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)
    print(f"Dataset sintetico guardado en {out} ({n} filas)")

if __name__ == "__main__":
    main()
