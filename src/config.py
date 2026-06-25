from pathlib import Path

# ============================
# PATHS
# ============================

# Carpeta raíz del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carpeta de datos
DATA_DIR = BASE_DIR / "data"

# Datos originales
RAW_DATA_DIR = DATA_DIR / "raw"

# Datos procesados
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Carpeta de imágenes
IMAGES_DIR = BASE_DIR / "images"

# Carpeta de reportes
REPORTS_DIR = BASE_DIR / "reports"