# Network Intrusion Detection

Bu projede NSL-KDD veri setindeki ağ bağlantı kayıtlarını kullanarak bir bağlantının `Normal` mı yoksa `Attack` mı olduğunu tahmin etmeye çalıştım. Bunun için Random Forest ve KNN modellerini aynı test verisi üzerinde denedim ve sonuçlarını karşılaştırdım.

> Bu proje canlı ağ trafiğini dinleyen bir sistem değildir. Hazırlanmış ağ bağlantı kayıtlarının özelliklerini inceleyerek her kaydın normal mi yoksa saldırı mı olduğunu tahmin eder.

## Proje Amacı

Bu projede cevaplamaya çalıştığım soru basitçe şu: Bir ağ bağlantısı normal mi, yoksa saldırı içeren bir bağlantı mı? Her kayıt iki sınıftan birine atanıyor:

- `Normal`: normal ağ trafiği
- `Attack`: saldırı içeren ağ trafiği

Accuracy değerine tek başına bakmak istemedim. Gerçek saldırıların ne kadarını yakalayabildiğini görmek için özellikle `Attack` recall değerini takip ettim; precision, F1-score ve confusion matrix sonuçlarını da birlikte değerlendirdim.

## Veri Seti

Projede NSL-KDD veri setinin hazır train-test ayrımını kullandım.

- Eğitim verisi: 125.973 kayıt
- Test verisi: 22.544 kayıt
- Model özellikleri: 41 sütun
- Hedef değişken: `target`

Ham veri dosyaları Git’e eklenmez. Kaynak adresi, checksum değerleri ve train/test alan farkı [`data/raw/SOURCE.md`](data/raw/SOURCE.md) dosyasında açıklanmıştır.

## Veri Hazırlama

Veriyi kullanmadan önce izlediğim sıra şöyle oldu:

1. Ham tab-delimited TXT dosyalarını CSV formatına dönüştürdüm.
2. `normal` etiketini `Normal`, normal dışındaki bütün etiketleri `Attack` yaptım.
3. `label` ve `target` sütunlarını model özelliklerinden ayırdım.
4. `difficulty_level` sütununu model girdisine dahil etmedim.
5. Sayısal sütunları `StandardScaler` ile ölçeklendirdim.
6. Kategorik sütunları `OneHotEncoder` ile sayısal forma dönüştürdüm.

Bu işlemleri `ColumnTransformer` ve model `Pipeline`'ları içinde tuttum. Böylece eğitim ve test verisine aynı hazırlama adımları uygulanıyor. Preprocessing eğitim verisi üzerinde öğreniliyor; test verisi yalnızca bu öğrenilen dönüşümlerden geçiriliyor.

Üretilen `data/processed/*.csv` ve `data/postprocess/*.csv` dosyaları yerel çalışma dosyalarıdır ve Git’te tutulmaz.

## Kullanılan Modeller

### Random Forest

İlk olarak Random Forest'ı denedim. Veri setinde çok sayıda özellik bulunduğu için başlangıç modeli olarak uygun olacağını düşündüm. Birden fazla karar ağacının sonuçlarını birleştirmesi de tek bir ağaca göre daha dengeli bir tahmin sağlayabilir. Kullandığım ayarlar:

- `n_estimators=200`
- `class_weight="balanced"`
- `random_state=13`
- `n_jobs=1`

### KNN

Karşılaştırma için KNN kullandım. Random Forest'tan farklı bir çalışma mantığı olduğu için iki yaklaşımın sonuçlarını görmek istedim. KNN uzaklık hesabına dayandığından, bu modelden önce sayısal özellikleri ölçeklendirmek önemliydi. Kullandığım ayarlar:

- `n_neighbors=5`
- `weights="distance"`
- `n_jobs=1`

## Model Sonuçları

Değerlendirmeyi modellerin eğitim sırasında görmediği NSL-KDD test verisi üzerinde yaptım. `Attack` sınıfını pozitif sınıf olarak kabul ettim.

| Model | Accuracy | Precision (Attack) | Recall (Attack) | F1-score (Attack) |
|---|---:|---:|---:|---:|
| Random Forest | 77,34% | 96,81% | 62,24% | 75,77% |
| KNN | **78,11%** | **96,83%** | **63,62%** | **76,79%** |

Bu ayarlarda KNN dört metrikte de Random Forest'tan biraz daha yüksek sonuç verdi. Aradaki fark çok büyük değil, ancak bu denemede KNN'i daha iyi model olarak gösteriyor. Yine de saldırı tespiti açısından false negative, yani gerçek saldırının normal tahmin edilmesi, özellikle dikkat edilmesi gereken hata türü. Bu yüzden sadece accuracy değerine bakarak karar vermek doğru olmaz.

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

Bu çalışma NSL-KDD benchmark verisiyle yaptığım bir sınıflandırma denemesidir. Model canlı ağ trafiğini dinlemiyor ve anlık paket analizi yapmıyor. Ayrıca saldırı türlerini tek tek tahmin etmek yerine problemi `Normal` ve `Attack` olmak üzere iki sınıfa indirdim. NSL-KDD test dağılımı gerçek bir üretim ağını birebir temsil etmeyebileceği için bu sonuçları üretim ortamı için güvenlik garantisi olarak yorumlamamak gerekir.

## Kaynaklar

- [NSL-KDD veri seti ve kaynak bilgileri](data/raw/SOURCE.md)
- [scikit-learn dokümantasyonu](https://scikit-learn.org/stable/)
