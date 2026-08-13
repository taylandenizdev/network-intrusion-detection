# NSL-KDD Veri Kaynağı

Kaynak: https://zenodo.org/records/17424143

İndirme tarihi: 2026-08-12

## Dosyalar

- `KDDTrain+.txt`
  - Satır: 125973
  - Ham satır alanı: 43
  - MD5: `120b13c9092ab72d4902f2079143cc2c`

- `KDDTest+.txt`
  - Satır: 22544
  - Ham satır alanı: 42
  - MD5: `1e53a506c102628114ca1b1fa509b6a8`

Kaynak test dosyasında `difficulty_level` alanı bulunmadığı için test satırları train dosyasından bir alan eksiktir. `data/txt_to_csv.py` iki dosyada ortak kolon düzenini kullanır; bu nedenle test CSV’sinde `difficulty_level` sütunu boş oluşur. Model hazırlama aşamasında bu sütun her iki veri setinden de kaldırılır.
