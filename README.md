# Pre-entrega 5: Pipeline Modular de Ingesta y Limpieza (ETL)

Pipeline ETL modularizado en Python que automatiza la extracción con optimización de memoria, limpieza/normalización de datos y exportación a formato **Apache Parquet** listo para modelos de Machine Learning.

## Estructura del Repositorio
```text
├── main.py                       # Punto de entrada y orquestación del pipeline
├── src/
│   ├── __init__.py
│   ├── extract.py                # Lectura de CSV con dtypes optimizados
│   ├── transform.py              # Normalización de columnas, deduplicación e imputación de nulos
│   └── load.py                   # Exportación en formato Parquet (PyArrow + Snappy)
├── data/processed/
│   └── datos_limpios.parquet     # Salida procesada final
├── requirements.txt
└── .gitignore                    # Excluye datasets crudos pesados (data/raw/)