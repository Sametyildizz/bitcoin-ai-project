import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from sklearn.preprocessing import MinMaxScaler
import yfinance as yf

print("1. Adım: Veriler yeniden yükleniyor ve ön işleme alınıyor...")
df = yf.download('BTC-USD', start='2020-01-01')
kapanis_fiyatlari = df[['Close']].values

# Veriyi ölçeklendirme
scaler = MinMaxScaler(feature_range=(0, 1))
normalize_fiyatlar = scaler.fit_transform(kapanis_fiyatlari)

# Eğitim ve Test setini ayırma (%80 Eğitim, %20 Test)
# Bu ayrım tezin metodoloji kısmı için çok önemlidir!
egitim_uzunlugu = int(len(normalize_fiyatlar) * 0.8)
train_data = normalize_fiyatlar[0:egitim_uzunlugu, :]

# 60 günlük pencereleri oluşturma
bakilacak_gun = 60
X_train, y_train = [], []

for i in range(bakilacak_gun, len(train_data)):
    X_train.append(train_data[i - bakilacak_gun:i, 0])
    y_train.append(train_data[i, 0])

X_train, y_train = np.array(X_train), np.array(y_train)
X_train = np.reshape(X_train, (X_train.shape[0], X_train.shape[1], 1))

print(f"Eğitim veri seti boyutu: {X_train.shape}")

print("\n2. Adım: Komplike Stacked (Çok Katmanlı) LSTM Mimarisi İnşa Ediliyor...")
# Tezi basitlikten kurtaran derin öğrenme mimarimiz
model = Sequential()

# 1. LSTM Katmanı + Dropout (Ezberlemeyi önlemek için)
model.add(LSTM(units=50, return_sequences=True, input_shape=(X_train.shape[1], 1)))
model.add(Dropout(0.2))

# 2. LSTM Katmanı + Dropout (Mimarinin derinliğini artırır)
model.add(LSTM(units=50, return_sequences=False))
model.add(Dropout(0.2))

# Çıkış Katmanı (Tek bir fiyat tahmini yapacağı için 1 nöron)
model.add(Dense(units=1))

# Modelin derlenmesi (Akademik standartlarda Adam optimizasyonu ve MSE hata metriği)
model.compile(optimizer='adam', loss='mean_squared_error')

print("\n3. Adım: Yapay Zekâ Eğitimi Başlıyor (Epoch: 10)...")
# Zaman kısıtından dolayı epoch sayısını 10 yapıyoruz, hızlıca sonuç almak için idealdir
history = model.fit(X_train, y_train, epochs=10, batch_size=32, validation_split=0.1)

print("\n--- MODEL EĞİTİMİ BAŞARIYLA TAMAMLANDI ---")

# 4. Adım: Eğitim Performansını Görselleştirme (Tez için 1. Grafik)
plt.figure(figsize=(10, 5))
plt.plot(history.history['loss'], label='Eğitim Kayıp (Train Loss)', color='blue')
plt.plot(history.history['val_loss'], label='Doğrulama Kayıp (Val Loss)', color='red')
plt.title('Model Eğitim Performansı (Kayıp Grafiği)')
plt.xlabel('Epoch (Tur Sayısı)')
plt.ylabel('Hata Değeri (MSE)')
plt.legend()
plt.show()

# Modeli ileride tahmin için kullanmak üzere kaydediyoruz
model.save('bitcoin_lstm_model.h5')
print("Model 'bitcoin_lstm_model.h5' olarak başarıyla kaydedildi.")