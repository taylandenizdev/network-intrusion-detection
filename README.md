# Network Intrusion Detection

Bu projede NSL-KDD veri seti kullanılarak ağ bağlantı kayıtlarının `Normal` veya `Attack` olarak sınıflandırılması amaçlanmıştır. Random Forest ve KNN algoritmaları eğitilmiş ve aynı test verisi üzerindeki sonuçları karşılaştırılmıştır.

> Bu proje canlı ağ trafiğini dinleyen bir sistem değildir. Hazırlanmış ağ bağlantı kayıtlarının özelliklerini inceleyerek her kaydın normal mi yoksa saldırı mı olduğunu tahmin eder.

## Proje Amacı

Ağ saldırılarının makine öğrenmesi yöntemleriyle tespit edilmesi, siber güvenlik alanındaki önemli sınıflandırma problemlerinden biridir. Bu çalışmada her bağlantı kaydı iki sınıftan birine atanır:

- `Normal`: normal ağ trafiği
- `Attack`: saldırı içeren ağ trafiği

Ana değerlendirme noktası, modelin gerçek saldırıları ne kadar yakalayabildiğini gösteren `Attack` recall değeridir. Accuracy, precision, F1-score ve confusion matrix sonuçları da destekleyici olarak raporlanmıştır.

## Veri Seti

Projede NSL-KDD veri setinin train-test ayrımı kullanılmıştır.

- Eğitim verisi: 125.973 kayıt
- Test verisi: 22.544 kayıt
- Model özellikleri: 41 sütun
- Hedef değişken: `target`

Ham veri dosyaları Git’e eklenmez. Kaynak adresi, checksum değerleri ve train/test alan farkı [`data/raw/SOURCE.md`](data/raw/SOURCE.md) dosyasında açıklanmıştır.

## Veri Hazırlama

1. Ham tab-delimited TXT dosyaları CSV formatına dönüştürülür.
2. `normal` etiketi `Normal`, diğer saldırı etiketleri `Attack` olarak birleştirilir.
3. `label` ve `target` sütunları model özelliklerinden ayrılır.
4. `difficulty_level` model girdisi olarak kullanılmaz.
5. Sayısal sütunlara `StandardScaler` uygulanır.
6. Kategorik sütunlar `OneHotEncoder` ile dönüştürülür.
7. Dönüşümler `ColumnTransformer` ve `Pipeline` içinde tutulur.

Preprocessing yalnızca eğitim verisi üzerinde fit edilir. Test verisine yalnızca eğitimden öğrenilen dönüşümler uygulanır.

Üretilen `data/processed/*.csv` ve `data/postprocess/*.csv` dosyaları yerel çalışma dosyalarıdır ve Git’te tutulmaz.

## Kullanılan Modeller

### Random Forest

Random Forest birden fazla karar ağacının sonuçlarını birleştiren ensemble sınıflandırma yöntemidir. Bu projedeki ayarlar:

- `n_estimators=200`
- `class_weight="balanced"`
- `random_state=13`
- `n_jobs=1`

### KNN

KNN, yeni bir kaydı en yakın komşularının sınıflarına göre sınıflandırır. Ölçeklenmiş özelliklerle çalışır. Bu projedeki ayarlar:

- `n_neighbors=5`
- `weights="distance"`
- `n_jobs=1`

## Model Sonuçları

Değerlendirme, modellerin eğitim sırasında görmediği NSL-KDD test verisi üzerinde yapılmıştır. `Attack` sınıfı pozitif sınıf olarak kabul edilmiştir.

| Model | Accuracy | Precision (Attack) | Recall (Attack) | F1-score (Attack) |
|---|---:|---:|---:|---:|
| Random Forest | 77,34% | 96,81% | 62,24% | 75,77% |
| KNN | **78,11%** | **96,83%** | **63,62%** | **76,79%** |

Mevcut ayarlarda KNN dört metrikte de Random Forest’tan daha yüksek sonuç vermiştir. Intrusion detection probleminde false negative, yani gerçek saldırının normal tahmin edilmesi, özellikle kritik bir hatadır.

## Confusion Matrix

### Random Forest

![Random Forest confusion matrix](reports/figures/random_forest_confusion_matrix.png)

### KNN

![KNN confusion matrix](reports/figures/knn_confusion_matrix.png)

## Kurulum ve Çalıştırma

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ham veri dosyalarını [`data/raw/SOURCE.md`](data/raw/SOURCE.md) içindeki kaynaktan indirip `data/raw/` klasörüne koyduktan sonra:

```bash
python data/txt_to_csv.py
python scripts/inspect_data.py
python scripts/prepare_labels.py
python -m scripts.train_and_evaluate
```

Son komut:

- Metrikleri `reports/metrics.csv` dosyasına yazar.
- Confusion matrix görsellerini `reports/figures/` klasörüne kaydeder.

Alternatif olarak tüm yolları açıkça verebilirsin:

```bash
python -m scripts.train_and_evaluate \
  --train data/postprocess/prepared_train.csv \
  --test data/postprocess/prepared_test.csv \
  --metrics-output reports/metrics.csv \
  --figures-dir reports/figures
```

## Proje Yapısı

```text
.
├── data/
│   ├── raw/SOURCE.md
│   ├── processed/       # Git'e eklenmeyen CSV'ler
│   └── postprocess/     # Git'e eklenmeyen hazırlanmış CSV'ler
├── reports/
│   ├── figures/
│   ├── metrics.csv
│   └── eda_summary.md
├── scripts/
│   ├── inspect_data.py
│   ├── prepare_labels.py
│   └── train_and_evaluate.py
├── src/nsl_kdd/
│   ├── models.py
│   └── preprocessing.py
├── requirements.txt
└── README.md
```

## Sınırlılıklar

- Çalışma NSL-KDD benchmark veri setindeki kayıtlarla sınırlıdır.
- Model canlı ağ trafiğinden anlık paket almamaktadır.
- Problem saldırı türlerini ayrı ayrı tahmin etmek yerine binary classification olarak ele alınmıştır.
- NSL-KDD test dağılımı gerçek bir üretim ağının trafik dağılımıyla aynı olmayabilir.
- Bu sonuçlar üretim ortamı için güvenlik garantisi olarak yorumlanmamalıdır.

## Kaynaklar

- [NSL-KDD veri seti ve kaynak bilgileri](data/raw/SOURCE.md)
- [scikit-learn dokümantasyonu](https://scikit-learn.org/stable/)
