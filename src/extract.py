from pathlib import Path
import pandas as pd


def extraer_datos(ruta_csv: str | Path) -> pd.DataFrame:
    """
    Lee un archivo CSV optimizando los tipos de datos desde la carga
    para reducir el uso de memoria RAM.
    """
    ruta = Path(ruta_csv)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontró el archivo de entrada: {ruta}")

    # Definición explícita de tipos para evitar sobrecosto de int64/object por defecto
    tipos_optimos = {
        "Customer ID": "string",
        "Gender": "category",
        "Contract Type": "category",
        "Payment Method": "category",
        "Tenure Months": "Int16",      # Soporta nulos con menor peso que int64
        "Monthly Charges": "float32",
        "Total Charges": "float32",
        "Churn": "category",
    }

    df = pd.read_csv(ruta, dtype=tipos_optimos)
    memoria_mb = df.memory_usage(deep=True).sum() / (1024 ** 2)
    print(f"[EXTRACT] Cargados {len(df)} registros ({memoria_mb:.3f} MB en memoria).")
    return df