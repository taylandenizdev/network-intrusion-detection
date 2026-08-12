# Network Intrusion Detection Final Medium Projesi

**Tarih:** 2026-08-12  
**Durum:** Tasarım onaylandı; Git checkpoint akışı eklendi  
**Çalışma alanı:** `/Users/taylandnz/Desktop/TurkiyeYapayZekaAkademisi/Machine Learning/`

## Amaç

NSL-KDD veri setindeki ağ bağlantısı kayıtlarını iki sınıftan birine ayıran bir makine öğrenmesi çalışması geliştirmek:

- `Normal`
- `Attack`

Projenin sonucu, Random Forest ve KNN modellerini aynı problem üzerinde karşılaştıran, metrikleri ve hata türlerini açıklayan bir Medium yazısı olacaktır.

## Kesin kapsam

- Veri seti: NSL-KDD.
- Problem tipi: binary classification.
- Modeller: Random Forest ve KNN.
- Birincil değerlendirme: `Attack` sınıfı recall değeri.
- Destekleyici değerlendirme: precision, F1-score, confusion matrix ve accuracy.
- Veri bölme: NSL-KDD'nin sağladığı eğitim ve test ayrımı korunacak.
- Medium yazısı: amaç, veri seti, veri hazırlama, model seçimi, sonuç karşılaştırması, hata analizi ve sınırlılıklar.

## Kapsam dışı

- Saldırı türlerini ayrı ayrı sınıflandıran multiclass model.
- SVM veya başka ek model.
- Canlı ağ trafiği dinleme.
- Gerçek zamanlı servis veya deployment.
- NSL-KDD üzerinde elde edilen sonucu gerçek üretim ağı performansı gibi sunmak.

## Veri ve hedef değişken

NSL-KDD'nin eğitim ve test dosyaları ayrı ayrı okunacak. Hedef sütunundaki `normal` etiketi `Normal`, diğer bütün saldırı etiketleri `Attack` olarak normalize edilecek. Veri setindeki zorluk/difficulty bilgisi model girdisi olarak kullanılmayacak.

Resmî eğitim/test ayrımı korunacağı için test verisiyle preprocessing öğrenilmeyecek. Encoder, scaler ve diğer dönüşümler yalnızca eğitim verisi üzerinde fit edilecek; test verisine yalnızca transform uygulanacak.

## Veri hazırlama akışı

1. Dosya adlarını, satır/sütun sayılarını ve kolon adlarını doğrula.
2. Veri tiplerini, eksik değerleri, duplicate kayıtları ve hedef dağılımını incele.
3. Hedef etiketlerini `Normal` ve `Attack` olarak ikili hale getir.
4. Hedef ve kullanılmayacak difficulty sütununu feature matrisinden çıkar.
5. Sayısal ve kategorik sütunları ayır.
6. Kategorik sütunları one-hot encoding ile dönüştür.
7. KNN mesafe hesabı kullandığı için sayısal özellikleri ölçekle.
8. Dönüşümleri `Pipeline`/`ColumnTransformer` sınırları içinde tutarak train-test leakage oluşmasını engelle.

## Model yaklaşımı

### Random Forest

Random Forest, ağ bağlantısı özellikleri ile saldırı etiketi arasındaki doğrusal olmayan ilişkileri yakalamak için kullanılacak. Modelin rastgelelik içeren adımları sabit `random_state` ile tekrarlanabilir hale getirilecek.

### KNN

KNN, benzer ağ bağlantılarının benzer sınıflara ait olduğu varsayımını test edecek. Ölçekleme bu model için zorunlu kabul edilecek; komşu sayısı ve mesafe ağırlığı açıkça dokümante edilecek.

Her modelin tahminleri aynı ayrılmış test seti üzerinde alınacak. Böylece karşılaştırma aynı veri ve aynı hedef tanımı üzerinden yapılacak.

## Değerlendirme ve hata analizi

Sonuç tablosunda her model için en az şu değerler yer alacak:

- `precision`
- `recall`
- `F1-score`
- `accuracy`

Confusion matrix üzerinde özellikle şu iki hata açıklanacak:

- **False negative:** Saldırı olduğu halde normal tahmin edilen kayıt.
- **False positive:** Normal olduğu halde saldırı tahmin edilen kayıt.

Intrusion detection bağlamında false negative daha kritik kabul edilecek; bu nedenle yalnızca accuracy yüksek olan model otomatik olarak kazanan ilan edilmeyecek. Model seçimi, Attack recall ve F1-score ile operasyonel hata maliyeti birlikte değerlendirilerek yapılacak.

## Medium yazısı taslağı

1. **Problem:** Ağ trafiğinde saldırı tespitinin neden önemli olduğu.
2. **Proje amacı:** Her bağlantı kaydını normal veya saldırı olarak sınıflandırmak.
3. **Veri seti:** NSL-KDD'nin kapsamı, hedef etiket ve kullanılan train/test ayrımı.
4. **Veri hazırlama:** Etiket dönüşümü, kategorik encoding, scaling ve leakage önleme.
5. **Model seçimi:** Random Forest ve KNN'nin kısa çalışma mantığı.
6. **Sonuçlar:** Metrik tablosu ve iki confusion matrix.
7. **Hata analizi:** False negative/false positive farkı ve Attack recall yorumu.
8. **Sınırlılıklar:** NSL-KDD'nin benchmark niteliği ve gerçek ağ ortamına doğrudan genellenememesi.
9. **Sonuç:** Hangi modelin bu veri ve hedef için daha uygun olduğu.

Kod parçaları yalnızca açıklanan preprocessing ve model kararlarını gösterecek kadar kullanılacak. Grafiklerin her biri başlık, eksen adı ve kısa yorumla desteklenecek.

## Tamamlanma ölçütleri

- [ ] NSL-KDD eğitim ve test dosyaları çalışma klasöründe doğrulandı.
- [ ] Binary hedef dağılımı raporlandı.
- [ ] Preprocessing yalnızca train üzerinde fit edildi.
- [ ] Random Forest ve KNN aynı test setinde çalıştırıldı.
- [ ] Metrik tablosu ve confusion matrix grafiklerinin ikisi de üretildi.
- [ ] False negative ve false positive farkı sonuç bölümünde açıklandı.
- [ ] Medium yazısı, ölçülen gerçek sonuçlar kullanılarak tamamlandı.
- [ ] Sınırlılıklar ve gerçek üretim sistemi olmadığı açıkça belirtildi.

## Çalışma kuralı

Kod ve deney adımları bu klasör içinde, küçük ve doğrulanabilir parçalar halinde ilerleyecek. Her önemli modelleme kararının gerekçesi ve gerçek çalıştırma çıktısı Medium taslağına aktarılacak.

## Git checkpoint akışı

Proje aynı klasör içinde local Git repository olarak tutulacak. Her anlamlı ve doğrulanmış aşamadan sonra checkpoint commit alınacak:

1. Proje iskeleti ve çalışma ortamı.
2. NSL-KDD schema ve veri inceleme raporu.
3. Leakage-safe preprocessing.
4. Random Forest ve KNN pipeline'ları.
5. Metrikler ve confusion matrix raporları.
6. Medium taslağı ve final dokümantasyonu.

`.venv/`, Python cache dosyaları, `.DS_Store` ve ham NSL-KDD `.txt` dosyaları commit edilmeyecek. Remote repository'ye push işlemi, remote adresi ve branch tercihi ayrıca netleştirilmeden yapılmayacak.
