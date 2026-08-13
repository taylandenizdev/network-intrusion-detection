# Network Intrusion Detection

Bu projede NSL-KDD veri seti kullanılarak ağ bağlantı kayıtlarının `Normal` veya `Attack` olarak sınıflandırılması amaçlanmıştır. Random Forest ve KNN algoritmaları eğitilmiş ve test verisi üzerindeki sonuçları karşılaştırılmıştır.

> Bu proje canlı ağ trafiğini dinleyen bir sistem değildir. Hazırlanmış ağ bağlantı kayıtlarının özelliklerini inceleyerek her kaydın normal mi yoksa saldırı mı olduğunu tahmin eder.

## Proje Amacı

Ağ saldırılarının makine öğrenmesi yöntemleriyle tespit edilmesi, siber güvenlik alanındaki önemli sınıflandırma problemlerinden biridir. Bu çalışmada her bağlantı kaydı, özellikleri kullanılarak iki sınıftan birine atanır:

- `Normal`: normal ağ trafiği
- `Attack`: saldırı içeren ağ trafiği

Çalışmanın amacı Random Forest ve KNN modellerini aynı veri hazırlama süreciyle eğitmek ve `Attack` sınıfını ne kadar başarılı tespit ettiklerini karşılaştırmaktır.

## Veri Seti

Projede NSL-KDD veri setinin resmi train-test ayrımı kullanılmıştır.

- Eğitim verisi: 125.973 kayıt
- Test verisi: 22.544 kayıt
- Özellik sayısı: 41
- Hedef değişken: `target`

Veri seti kaynağı ve dosya bütünlük bilgileri [`data/raw/SOURCE.md`](data/raw/SOURCE.md) dosyasında bulunmaktadır.

## Veri Hazırlama

Veri hazırlama aşamalarında:

1. TXT dosyaları CSV formatına dönüştürüldü.
2. `normal` etiketi `Normal`, diğer saldırı türleri `Attack` olarak birleştirildi.
3. `label` ve `target` sütunları model özelliklerinden ayrıldı.
4. Sayısal sütunlara `StandardScaler` uygulandı.
5. Kategorik sütunlar `OneHotEncoder` ile sayısal forma dönüştürüldü.
6. Bu işlemler `ColumnTransformer` ve `Pipeline` kullanılarak gerçekleştirildi.

Preprocessing yalnızca eğitim verisi üzerinde öğrenildi; test verisi eğitimden öğrenilen dönüşümlerle işlendi.

## Kullanılan Modeller

### Random Forest

Random Forest birden fazla karar ağacının sonuçlarını birleştirerek sınıflandırma yapan bir ensemble yöntemidir. Projede 200 karar ağacı kullanılmıştır.

### KNN

KNN, yeni bir kaydı kendisine en yakın komşuların sınıflarına göre sınıflandırır. Projede en yakın 5 komşu kullanılmış ve uzaklığa göre ağırlıklandırma yapılmıştır.

## Model Sonuçları

Değerlendirme, modelin daha önce görmediği NSL-KDD test verisi üzerinde yapılmıştır. `Attack` sınıfı pozitif sınıf olarak kabul edilmiştir.

| Model | Accuracy | Precision (Attack) | Recall (Attack) | F1-score (Attack) |
|---|---:|---:|---:|---:|
| Random Forest | 77,34% | 96,81% | 62,24% | 75,77% |
| KNN | **78,11%** | **96,83%** | **63,62%** | **76,79%** |

Bu sonuçlara göre mevcut ayarlarda KNN modeli dört metrikte de Random Forest modelinden daha yüksek sonuç vermiştir. Bununla birlikte saldırı tespitinde recall değeri özellikle önemlidir; çünkü gerçek bir saldırının `Normal` olarak tahmin edilmesi kaçırılmış saldırı anlamına gelir.

## Confusion Matrix

### Random Forest

![Random Forest confusion matrix](reports/figures/random_forest_confusion_matrix.png)

### KNN

![KNN confusion matrix](reports/figures/knn_confusion_matrix.png)

## Kurulum

Projeyi çalıştırmak için Python sanal ortamını oluşturup bağımlılıkları yükleyin:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Çalıştırma

Hazırlanmış verilerle modelleri eğitmek ve değerlendirmek için proje kök dizininde şu komutu çalıştırın:

```bash
python -m scripts.train_and_evaluate \
  --train data/postprocess/prepared_train.csv \
  --test data/postprocess/prepared_test.csv \
  --metrics-output reports/metrics.csv \
  --figures-dir reports/figures


## Kaynaklar

- [NSL-KDD veri seti ve kaynak bilgileri](data/raw/SOURCE.md)
- [scikit-learn dokümantasyonu](https://scikit-learn.org/stable/)
