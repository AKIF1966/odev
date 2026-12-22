# ==============================================================
# DENETLENMİŞ VE DÜZENLENMİŞ SEPET YÖNETİM SİSTEMİ (PEP 8)
# ==============================================================

sepet_listesi = [100.0, 250.0, 75.0]
print("--- Yapay Zekâ Sepet Yönetim Sistemi ---")

while True:
    girdi = input("Ürün fiyatı giriniz veya çıkmak için 'ÇIKIŞ' yazınız: ").strip()

    if girdi.upper() == "ÇIKIŞ":
        print("Hesaplama yapılıyor...")
        break

    try:
        fiyat = float(girdi)
        if fiyat <= 0:
            print("Uyarı: Ürün fiyatı sıfırdan büyük olmalıdır.")
            continue
    except ValueError:
        print("Hata: Lütfen geçerli bir sayı veya 'ÇIKIŞ' giriniz.")
        continue

    sepet_listesi.append(fiyat)
    print(f"Ürün eklendi. Sepetteki Ürün Sayısı: {len(sepet_listesi)}")

sayac = 0
while sayac < len(sepet_listesi):
    print(f"Doğrulanıyor... Ürün {sayac + 1}: {sepet_listesi[sayac]:.2f} TL")
    sayac += 1

print("\n--- Sepetteki Tüm Ürünler ---")
for sira, urun in enumerate(sepet_listesi, start=1):
    print(f"{sira}. Ürün: {urun:.2f} TL")

if sepet_listesi:
    son_indeks = len(sepet_listesi) - 1
    print(f"\nEn son eklenen ürünün fiyatı: {sepet_listesi[son_indeks]:.2f} TL")
    print(f"Toplam Tutar: {sum(sepet_listesi):.2f} TL")
else:
    print("\nSepette ürün bulunmuyor.")
