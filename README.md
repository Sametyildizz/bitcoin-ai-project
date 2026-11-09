# bitcoin-ai-project

## Bitcoin Fiyat Tahmini İçin LSTM Tabanlı Yapay Zekâ Modeli

**İstanbul Gelişim Üniversitesi — Mühendislik ve Mimarlık Fakültesi, Bilgisayar Mühendisliği Bölümü**
**Bitirme Projesi II (2026)**

- **Hazırlayan:** Samet YILDIZ (220403821)
- **Danışman:** Dr. Öğr. Üyesi Oğuzhan ÖZTAŞ
- **İkinci Danışman:** Arş. Gör. Hasan YILDIRIM

Bu depo; bitirme tezimin tam metnini, sunumunu, kaynak kodlarını, eğitilmiş modeli ve tezde kullanılan tüm görselleri içerir.

---

## 🎯 Projenin Amacı

Finansal piyasalarda zaman serisi tahmini, verinin doğrusal olmayan ve kaotik yapısı nedeniyle makine öğrenmesinin en zor alanlarından biridir. Kripto para piyasasının en yüksek hacimli ve en oynak varlığı olan **Bitcoin**, bu problem için ideal bir test alanıdır.

Projenin amacı:

> Bitcoin'in günlük kapanış fiyatlarını kullanarak **LSTM (Long Short-Term Memory)** tabanlı bir derin öğrenme modeliyle **ertesi günün kapanış fiyatını tahmin etmek** ve modelin başarısını **RMSE** ve **MAE** metrikleriyle nesnel olarak değerlendirmek.

Klasik istatistiksel yöntemler (ör. ARIMA) doğrusallık ve durağanlık varsayımlarına dayanır; Bitcoin fiyatları ise bu varsayımları sağlamaz. LSTM, geçit (gate) mekanizması sayesinde hem kısa hem uzun vadeli bağımlılıkları öğrenebildiği ve klasik RNN'lerdeki kaybolan gradyan problemini çözdüğü için tercih edilmiştir.

---

## 🔬 Veri Bilimi Süreci (Uçtan Uca Hat)

![Sistem Akış Diyagramı](gorseller/sistem_akis_diyagrami.png)

```
Veri çekme → Kapanış fiyatını seçme → Min-Max normalizasyon → 60 günlük pencere
→ Eğitim/Test ayrımı (%80/%20) → Stacked LSTM eğitimi → Tahmin → Ters ölçekleme → RMSE/MAE
```

### 1. Veri Toplama
- **Kaynak:** Yahoo Finance, `yfinance` API'si ile programatik olarak
- **Varlık:** `BTC-USD`
- **Aralık:** 01.01.2020 – günümüz, **günlük** veriler
- **Kullanılan değişken:** Kapanış (`Close`) fiyatı — tek değişkenli (univariate) zaman serisi

### 2. Veri Ön İşleme — Min-Max Normalizasyon
Bitcoin fiyatı birkaç bin dolardan 100.000 USD seviyelerine kadar çok geniş bir aralıkta hareket eder. Bu ölçek farkı sinir ağının gradyan kararlılığını bozacağından veriler `MinMaxScaler` ile **[0, 1]** aralığına sıkıştırılmıştır:

$$x' = \frac{x - x_{min}}{x_{max} - x_{min}}$$

Tahminler sonrasında `inverse_transform` ile tekrar **USD** cinsine çevrilir.

### 3. Kaydırılan Pencere (Sliding Window)
Zaman serisi, denetimli öğrenme problemine dönüştürülmüştür:
- **Girdi (X):** Son **60 günün** normalize kapanış fiyatları
- **Hedef (y):** **61. günün** kapanış fiyatı

Veri, LSTM'in beklediği 3 boyutlu tensör yapısına getirilir: `[örnek sayısı, zaman adımı (60), özellik (1)]`.

### 4. Eğitim / Test Ayrımı
Zamansal sıranın bozulmaması (veri sızıntısı olmaması) için veri **karıştırılmadan**, kronolojik olarak bölünmüştür:
- İlk **%80** → Eğitim (bunun %10'u doğrulama için ayrılır)
- Son **%20** → Test (test pencerelerinin ilki için eğitimin son 60 günü bağlam olarak kullanılır)

### 5. Model Mimarisi — Stacked (Çok Katmanlı) LSTM

| Katman | Yapılandırma | Görevi |
|---|---|---|
| LSTM-1 | 50 birim, `return_sequences=True` | Kısa vadeli örüntüleri öğrenir, diziyi bir sonraki katmana aktarır |
| Dropout | 0.2 | Aşırı öğrenmeyi (overfitting) engeller |
| LSTM-2 | 50 birim, `return_sequences=False` | Daha soyut, uzun vadeli trendleri özetler |
| Dropout | 0.2 | Regülasyon |
| Dense | 1 nöron | Ertesi günün fiyat tahmini |

- **Optimizasyon:** Adam
- **Kayıp fonksiyonu:** Ortalama Kare Hata (MSE)
- **Epoch:** 10 — **Batch size:** 32

![Kayıp Grafiği](gorseller/kayip_grafigi.png)

Eğitim ve doğrulama kayıplarının birlikte düşmesi, modelin ezberlemeden genelleme yaptığını gösterir.

### 6. Değerlendirme Metrikleri

**RMSE (Kök Ortalama Kare Hata)** — büyük hataları daha ağır cezalandırır:

$$RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i - \hat{y}_i)^2}$$

**MAE (Ortalama Mutlak Hata)** — ortalama kaç dolar sapıldığını doğrudan gösterir:

$$MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i - \hat{y}_i|$$

---

## 📊 Sonuçlar

| Metrik | Değer | Yorum |
|---|---|---|
| **RMSE** | **6476.29 USD** | Ani piyasa kırılımlarında sapma oluşabildiğini gösterir |
| **MAE** | **5452.17 USD** | Modelin günlük ortalama sapma düzeyi |

![Gerçek vs Tahmin](gorseller/tahmin_karsilastirma.png)

**Bulgular:**
- Model, Bitcoin'in **makro trendlerini** (yükseliş/düşüş dönemlerini) büyük ölçüde yakalamaktadır.
- RMSE'nin MAE'ye yakın olması, modelin test boyunca aşırı uç ve ters yönlü hatalar üretmediğini, dengeli bir hata profiline sahip olduğunu gösterir.
- Ani ve sert fiyat hareketlerinde tahmin, gerçek fiyatın bir miktar gerisinde kalmaktadır (gecikme etkisi) — bu, yalnızca geçmiş fiyatla beslenen modellerin bilinen bir sınırlamasıdır.

## ⚠️ Sınırlılıklar ve Gelecek Çalışmalar
- Model yalnızca **kapanış fiyatı** ile eğitilmiştir; haber akışı, piyasa duyarlılığı, teknik indikatörler, işlem hacmi ve zincir üstü (on-chain) veriler kapsam dışındadır.
- Gelecekte: **çok değişkenli** veri yapıları, **duygu analizi** (sosyal medya/haber), **çok adımlı tahmin**, GRU/Transformer karşılaştırmaları ve hiperparametre optimizasyonu ile performans artırılabilir.

> **Uyarı:** Bu proje akademik bir çalışmadır; yatırım tavsiyesi değildir.

---

## 📁 Depo Yapısı

```
bitcoin-ai-project/
├── src/
│   ├── bitcoinAIprojesi.py     # Ortam/kütüphane testi (yfinance bağlantısı)
│   ├── veri_isleme.py          # Veri çekme, normalizasyon, 60 günlük pencere
│   ├── model_egitimi.py        # Stacked LSTM kurulumu, eğitimi, kayıp grafiği, model kaydı
│   ├── tahmin_test.py          # Test tahmini, RMSE/MAE, gerçek vs tahmin grafiği
│   └── bitcoin_lstm_model.h5   # Eğitilmiş model
├── tez/
│   ├── Samet_Yildiz_Bitirme_Tezi.pdf
│   ├── Samet_Yildiz_Bitirme_Tezi.docx
│   └── TEZ.md                  # Tezin Markdown hâli
├── sunum/
│   └── Bitcoin_LSTM_Sunum_v2.pptx
├── gorseller/                  # Tezde kullanılan grafik ve diyagramlar
├── requirements.txt
└── README.md
```

## 🚀 Kurulum ve Çalıştırma

```bash
git clone https://github.com/<kullanici-adi>/bitcoin-ai-project.git
cd bitcoin-ai-project
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
cd src
python veri_isleme.py        # Veri ön işleme adımlarını gösterir
python model_egitimi.py      # Modeli eğitir ve bitcoin_lstm_model.h5 olarak kaydeder
python tahmin_test.py        # Test seti üzerinde tahmin ve RMSE/MAE hesaplar
```

> Not: Veriler her çalıştırmada güncel olarak indirildiği için sonuçlar tezdeki değerlerden farklılık gösterebilir.

## 🛠️ Kullanılan Teknolojiler
Python · TensorFlow / Keras · scikit-learn · pandas · NumPy · Matplotlib · yfinance

## 📄 Lisans
Kod MIT lisansı ile sunulmuştur. Tez metni ve sunum, kaynak gösterilerek akademik amaçla kullanılabilir.
