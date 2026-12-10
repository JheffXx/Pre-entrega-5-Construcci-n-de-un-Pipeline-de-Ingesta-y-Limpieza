from pathlib import Path
import pandas as pd


def cargar_a_parquet(df: pd.DataFrame, ruta_salida: str | Path) -> Path:
    """
    Exporta el DataFrame limpio a formato Apache Parquet con compresión Snappy.
    """
    ruta = Path(ruta_salida)
    ruta.parent.mkdir(parents=True, exist_ok=True)

    df.to_parquet(ruta, engine="pyarrow", compression="snappy", index=False)
    tamano_kb = ruta.stat().st_size / 1024
    print(f"[LOAD] Archivo Parquet guardado en '{ruta}' ({tamano_kb:.2f} KB, {len(df)} filas).")
    return ruta