# Olist E-Ticaret Veri Analizi: SQL ve Hipotez Testleri

Brezilya'nın en büyük e-ticaret pazaryerlerinden Olist'in yaklaşık 100 bin siparişlik
gerçek verisi üzerinde SQL ile veri keşfi ve istatistiksel hipotez testleri.

## Öne Çıkan Bulgular

1. **Geç teslimat, yorum puanını ortalama 1,73 puan düşürüyor** (4,29 → 2,57).
   Welch t testi p < 0.001, Cohen's d = −1,45 (çok büyük etki).
2. **Müşteriyi rahatsız eden yavaşlık değil, verilen sözün tutulmaması.**
   Uzak kuzey eyaletlerinde (AM, RO) teslimat 3–4 hafta sürse de geç teslimat oranı
   %3–4. En yüksek geç teslimat oranları kuzeydoğuda (AL %23,9, MA %19,7) ve RJ'de (%13,5).
3. **İstatistiksel anlamlılık ≠ pratik önem.** Ödeme tipi ile ürün kategorisi arasındaki
   ilişki anlamlı (p < 0.001) ama çok zayıf (Cramér's V = 0,045).

**Öneri:** Tahmini teslim tarihi hesaplaması, özellikle kuzeydoğu eyaletleri ve
Rio de Janeiro için gözden geçirilmeli.

## Veri

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce),
2016–2018 arası 9 ilişkili tablo.

```mermaid
erDiagram
    customers ||--o{ orders : customer_id
    orders ||--o{ order_items : order_id
    orders ||--o{ order_payments : order_id
    orders ||--o{ order_reviews : order_id
    products ||--o{ order_items : product_id
    sellers ||--o{ order_items : seller_id
    category_translation ||--o{ products : product_category_name
```

> Not: `customer_id` her sipariş için ayrı üretiliyor; gerçek müşteriyi
> `customer_unique_id` tanımlıyor.

## Analizler

### 1. Geç teslimat ve yorum puanı (Welch t testi)
![Puan dağılımı](reports/figures/puan_dagilimi_teslimat.png)

| | Değer |
|---|---|
| Ortalama fark | −1,73 puan (%95 GA: [−1,77, −1,69]) |
| t istatistiği | −89,38 |
| p-değeri | < 0.001 |
| Cohen's d | −1,45 |

Varyanslar ve grup büyüklükleri farklı olduğu için Welch t testi kullanıldı.
Puanlar normal dağılmasa da büyük örneklemde Merkezi Limit Teoremi geçerlidir.
Birden fazla yorumu olan siparişlerde puan ortalaması alındı.

### 2. Eyaletlere göre teslim süresi (ANOVA)
![Eyalet teslim süresi](reports/figures/eyalet_teslim_suresi.png)

- En az 100 siparişi olan 24 eyalet dahil edildi.
- Levene testi varyansların eşit olmadığını gösterdi; bu yüzden ANOVA sonucu,
  varsayımı daha az olan Kruskal-Wallis testiyle de doğrulandı.
- ANOVA ve Kruskal-Wallis testlerinin ikisi de p < 0.001 → eyaletler arasında
  teslim süresi anlamlı şekilde farklı.
- Etki büyüklüğü η² (eta kare) ile ölçüldü; değerler `notebooks/02_hipotez_testleri.ipynb` içinde.
- En hızlı: SP (medyan 7,2 gün) · En yavaş: AM (medyan 25,9 gün).

### 3. Ödeme tipi ve ürün kategorisi (Ki-kare)
![Ödeme kategori ısı haritası](reports/figures/odeme_kategori_isi_haritasi.png)

- En çok sipariş alan 10 kategori; en küçük beklenen frekans 55,5 (≥ 5).
- χ² = 362,95, sd = 27, p < 0.001, ancak Cramér's V = 0,045 → çok zayıf ilişki.
- Bilgisayar aksesuarları (%25,7) ve telefon (%22,6) kategorilerinde boleto oranı
  biraz daha yüksek (test edilmemiş hipotez: yüksek ürün fiyatı).

## Sınırlılıklar
- Veri gözlemseldir; bulgular ilişki gösterir, nedensellik kanıtlamaz.
- Birden fazla ödeme veya ürün içeren siparişlerde ilk ödeme ve ilk ürün kullanıldı.

## Proje Yapısı
```
├── data/raw/          # CSV dosyaları (repoda yok, Kaggle'dan indirilir)
├── sql/               # Analizde kullanılan SQL sorguları
├── src/
│   ├── load_to_sqlite.py   # CSV → SQLite yükleyici
│   └── db.py               # Sorgu yardımcı fonksiyonları
├── notebooks/
│   ├── 01_veri_kesfi.ipynb
│   └── 02_hipotez_testleri.ipynb
└── reports/figures/   # Grafikler
```

## Nasıl Çalıştırılır
```bash
git clone https://github.com/gizzemcann/olist-eticaret-analizi.git
cd olist-eticaret-analizi
conda create -n olist python=3.11 -y
conda activate olist
pip install -r requirements.txt
```
1. Veri setini Kaggle'dan indirip CSV dosyalarını `data/raw/` klasörüne koyun.
2. Veritabanını oluşturun: `python src/load_to_sqlite.py`
3. `jupyter notebook` ile `notebooks/` klasöründeki notebook'ları çalıştırın.

## Kullanılan Teknolojiler
Python · SQLite · SQL · pandas · NumPy · SciPy · Matplotlib · Seaborn · Jupyter