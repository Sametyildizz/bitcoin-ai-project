import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import yfinance as yf

print("1. Adım: Kaydedilen LSTM modeli ve test verileri yükleniyor...")
# Modeli geri çağırıyoruz
model = load_model('bitcoin_lstm_model.h5')

# Verileri tekrar çekip test setini ayırıyoruz
df = yf.download('BTC-USD', start='2020-01-01')
kapanis_fiyatlari = df[['Close']].values

scaler = MinMaxScaler(feature_range=(0, 1))
normalize_fiyatlar = scaler.fit_transform(kapanis_fiyatlari)

# Eğitim/Test ayrım noktası (%80)
egitim_uzunlugu = int(len(normalize_fiyatlar) * 0.8)

# Test verisi için geçmiş 60 günü de hesaba katmalıyız
test_data = normalize_fiyatlar[egitim_uzunlugu - 60:, :]

X_test = []
y_test = kapanis_fiyatlari[egitim_uzunlugu:, :] # Gerçek fiyatlar (Dolar bazında)

for i in range(60, len(test_data)):
    X_test.append(test_data[i-60:i, 0])

X_test = np.array(X_test)
X_test = np.reshape(X_test, (X_test.shape[0], X_test.shape[1], 1))

print("\n2. Adım: Yapay zekâ test verilerini tahmin ediyor...")
tahminler = model.predict(X_test)

# Skalayı (0-1 arasını) tekrar gerçek dolar fiyatlarına geri döndürüyoruz
tahminler = scaler.inverse_transform(tahminler)

# 3. Adım: Akademik Başarı Metriklerinin Hesaplanması
rmse = np.sqrt(mean_squared_error(y_test, tahminler))
mae = mean_absolute_error(y_test, tahminler)

print("\n--- TEST VE BAŞARI METRİKLERİ SONUÇLARI ---")
print(f"Köke Alınmış Ortalama Kare Hata (RMSE): {rmse:.2f} USD")
print(f"Ortalama Mutlak Hata (MAE): {mae:.2f} USD")

# 4. Adım: Gerçek Fiyat vs Tahmin Grafiği (Tezin Başyapıt Görseli)
plt.figure(figsize=(14, 7))
plt.plot(y_test, color='black', label='Gerçek Bitcoin Fiyatı (Actual Price)')
plt.plot(tahminler, color='green', label='Yapay Zekâ LSTM Tahmini (Predicted Price)')
plt.title('Bitcoin Gerçek Fiyat ve LSTM Modeli Tahmin Karşılaştırması')
plt.xlabel('Zaman (Test Günleri)')
plt.ylabel('Fiyat (USD)')
plt.legend()
plt.grid(True)
plt.show()
