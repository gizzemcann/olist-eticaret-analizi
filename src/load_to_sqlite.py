"""Olist CSV dosyalarını tek bir SQLite veritabanına yükler."""
import sqlite3
from pathlib import Path

import pandas as pd

# Proje kök klasörü: bu dosyanın bir üst klasörü
PROJE_KOKU = Path(__file__).resolve().parents[1]
RAW_DIR = PROJE_KOKU / "data" / "raw"
DB_PATH = PROJE_KOKU / "data" / "olist.db"

# Tablo adı -> CSV dosya adı
TABLOLAR: dict[str, str] = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}


def csv_yukle(baglanti: sqlite3.Connection, tablo_adi: str, dosya_adi: str) -> int:
    """Bir CSV dosyasını okuyup veritabanına tablo olarak yazar, satır sayısını döndürür."""
    dosya_yolu = RAW_DIR / dosya_adi
    if not dosya_yolu.exists():
        raise FileNotFoundError(f"Dosya bulunamadı: {dosya_yolu}")

    df = pd.read_csv(dosya_yolu)
    df.to_sql(tablo_adi, baglanti, if_exists="replace", index=False)
    return len(df)


def main() -> None:
    with sqlite3.connect(DB_PATH) as baglanti:
        for tablo, dosya in TABLOLAR.items():
            satir_sayisi = csv_yukle(baglanti, tablo, dosya)
            print(f"{tablo:<22} {satir_sayisi:>10,} satır yüklendi")
    print(f"\nVeritabanı hazır: {DB_PATH}")


if __name__ == "__main__":
    main()