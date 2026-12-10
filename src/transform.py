import re
import pandas as pd


def normalizar_nombres_columnas(df: pd.DataFrame) -> pd.DataFrame:
    """Convierte los nombres de columnas a formato snake_case limpio."""
    df = df.copy()
    df.columns = [
        re.sub(r"[^a-z0-9]+", "_", col.strip().lower()).strip("_")
        for col in df.columns
    ]
    return df


def eliminar_duplicados(df: pd.DataFrame, subset_id: str | None = None) -> pd.DataFrame:
    """Elimina filas duplicadas exactas o repetidas por identificador clave."""
    filas_antes = len(df)
    df_limpio = df.drop_duplicates(subset=[subset_id] if subset_id else None, keep="first").copy()
    eliminados = filas_antes - len(df_limpio)
    print(f"[TRANSFORM] Duplicados eliminados: {eliminados}")
    return df_limpio


def gestionar_valores_nulos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Trata valores nulos de forma justificada según la naturaleza de cada campo:
    - IDs o target nulos: se eliminan (son críticos y no imputables).
    - Numéricos: imputación con la mediana (robusta frente a outliers).
    - Categóricos: imputación con la moda o categoría explícita 'desconocido'.
    """
    df = df.copy()

    # 1. Eliminar registros sin identificador o variable objetivo
    columnas_criticas = [c for c in ["customer_id", "churn"] if c in df.columns]
    if columnas_criticas:
        df = df.dropna(subset=columnas_criticas)

    # 2. Imputar columnas numéricas con la mediana
    for col in df.select_dtypes(include=["number"]).columns:
        if df[col].isnull().any():
            mediana = df[col].median()
            if pd.api.types.is_integer_dtype(df[col]):
                mediana = int(round(mediana))
            df[col] = df[col].fillna(mediana)

    # 3. Imputar columnas categóricas con la moda
    for col in df.select_dtypes(include=["category", "object"]).columns:
        if df[col].isnull().any():
            moda = df[col].mode(dropna=True)
            valor_imputacion = moda.iloc[0] if not moda.empty else "desconocido"
            if isinstance(df[col].dtype, pd.CategoricalDtype) and valor_imputacion not in df[col].cat.categories:
                df[col] = df[col].cat.add_categories([valor_imputacion])
            df[col] = df[col].fillna(valor_imputacion)

    print(f"[TRANSFORM] Nulos restantes en el dataset: {int(df.isnull().sum().sum())}")
    return df


def ejecutar_transformacion(df: pd.DataFrame) -> pd.DataFrame:
    """Orquesta todas las etapas de limpieza y normalización."""
    df = normalizar_nombres_columnas(df)
    df = eliminar_duplicados(df, subset_id="customer_id" if "customer_id" in df.columns else None)
    df = gestionar_valores_nulos(df)
    return df