from pathlib import Path
from src.extract import extraer_datos
from src.transform import ejecutar_transformacion
from src.load import cargar_a_parquet

INPUT_CSV = Path("data/raw/clientes_telco_raw.csv")
OUTPUT_PARQUET = Path("data/processed/datos_limpios.parquet")


def run_pipeline() -> None:
    print("=== Iniciando Pipeline ETL ===")
    df_crudo = extraer_datos(INPUT_CSV)
    df_limpio = ejecutar_transformacion(df_crudo)
    cargar_a_parquet(df_limpio, OUTPUT_PARQUET)
    print("=== Pipeline finalizado con éxito ===")


if __name__ == "__main__":
    run_pipeline()