import pandas as pd
import yfinance as yf

print("Kütüphaneler başarıyla yüklendi!")

# Test için Bitcoin'in dünkü verisini çekelim
data = yf.download('BTC-USD', period='1d')
print(data)
