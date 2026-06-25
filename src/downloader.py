from pathlib import Path

import pandas as pd

from config import RAW_DATA_DIR


def create_sample_dataset() -> pd.DataFrame:
    """
    Crea un pequeño conjunto de datos de ejemplo.
    """

    data = {
        "year": [2021, 2022, 2023, 2024],
        "inflation": [5.62, 13.12, 9.28, 5.20],
    }

    return pd.DataFrame(data)


def save_dataset(df: pd.DataFrame, filename: str) -> Path:
    """
    Guarda un DataFrame dentro de data/raw.
    """

    output_path = RAW_DATA_DIR / filename

    df.to_csv(output_path, index=False)

    return output_path