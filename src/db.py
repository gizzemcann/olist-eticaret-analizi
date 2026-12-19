"""SQLite veritabanına sorgu göndermek için yardımcı fonksiyonlar."""
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

PROJE_KOKU = Path(__file__).resolve().parents[1]
DB_PATH = PROJE_KOKU / "data" / "olist.db"
SQL_DIR = PROJE_KOKU / "sql"


def sorgu(sql: str) -> pd.DataFrame:
    """SQL metnini çalıştırır, sonucu DataFrame olarak döndürür."""
    if not DB_PATH.exists():
        raise FileNotFoundError("Veritabanı yok. Önce src/load_to_sqlite.py çalıştırın.")
    with closing(sqlite3.connect(DB_PATH)) as baglanti:
        return pd.read_sql(sql, baglanti)


def sql_dosyasi(dosya_adi: str) -> pd.DataFrame:
    """sql/ klasöründeki bir .sql dosyasını çalıştırır."""
    yol = SQL_DIR / dosya_adi
    if not yol.exists():
        raise FileNotFoundError(f"SQL dosyası bulunamadı: {yol}")
    return sorgu(yol.read_text(encoding="utf-8"))