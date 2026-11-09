import pandas as pd
import numpy as np
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler

print("1. Adım: Bitcoin tarihsel verileri indiriliyor (2020'den bugüne)...")
# Tezin derinliği için 2020'den bugüne olan geniş zaman serisi verisini çekiyoruz
df = yf.download('BTC-USD', start='2020-01-01')

# Raporumuzda belirttiğimiz gibi Kapanış (Close) fiyatlarına odaklanıyoruz
kapanis_fiyatlari = df[['Close']].values

print("2. Adım: Veriler 0 ile 1 arasına normalize ediliyor (MinMax Scaling)...")
# Yüksek oynaklığı dengelemek için veriyi sıkıştırıyoruz
scaler = MinMaxScaler(feature_range=(0, 1))
normalize_fiyatlar = scaler.fit_transform(kapanis_fiyatlari)

print(f"-> Ham Fiyat Örneği: {kapanis_fiyatlari[0][0]:.2f} USD")
print(f"-> Normalize Edilmiş Hali: {normalize_fiyatlar[0][0]:.4f}")

print("\n3. Adım: Yapay zekâ için 60 günlük 'Bakış Pencereleri' oluşturuluyor...")
bakilacak_gun = 60
X = []
y = []

# Sliding Window (Kaydırılan Pencere) mantığı ile X ve y matrislerini oluşturuyoruz
for i in range(bakilacak_gun, len(normalize_fiyatlar)):
    X.append(normalize_fiyatlar[i - bakilacak_gun:i, 0]) # Son 60 günün fiyatları (Giriş verisi)
    y.append(normalize_fiyatlar[i, 0])                   # Sonraki günün fiyatı (Hedef veri)

X, y = np.array(X), np.array(y)

# LSTM modelinin okuyabilmesi için veriyi 3 boyutlu [Samples, Timesteps, Features] matrisine çeviriyoruz
X = np.reshape(X, (X.shape[0], X.shape[1], 1))

print("\n--- VERİ ÖN İŞLEME BAŞARIYLA TAMAMLANDI ---")
print(f"Giriş Matris Yapısı (X shape): {X.shape}")
print(f"Hedef Matris Yapısı (y shape): {y.shape}")
print(f"Model toplamda {X.shape[0]} farklı geçmiş veri kalıbından ders çıkaracak.")