# Project settings: input/output paths, timezone and CSV quoting.
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_JSON = PROJECT_ROOT / "data" / "raw" / "case.json"
OUTPUT_DIR = PROJECT_ROOT / "output"

SOURCE_TZ = "UTC"
TARGET_TZ = "America/Sao_Paulo"   # Brazilian time (UTC-3)
