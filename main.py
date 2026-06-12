# Dış modüller
# 3 tip -> 
# 1. tip -> Python built-in modüller
# import {modül_adı} 
import math # -> Dosyanın en başında yazılır
# 2. tip -> Projedeki diğer dosyalar
#import hesaplama -> tüm dosyayı
# X modülünden Y işlevini import edebilirsin
from hesaplama import kdvHesapla
# 3.tip modül => 3. parti modüller -> pip install {modül_adı}
import requests

print("Merhaba")

sayi = math.sqrt(16)
print(sayi)

#print(hesaplama.kdvHesapla(100))
print(kdvHesapla(100))

response = requests.get("https://google.com.tr")
print(response.status_code)
