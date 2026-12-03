from pathlib import Path
import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def get_connection():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError(f"Falta DATABASE_URL en {BASE_DIR / '.env'}")
    return psycopg.connect(database_url, row_factory=dict_row)