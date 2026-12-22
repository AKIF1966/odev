
print("=== KOD-ASİSTAN: DİNAMİK SEPET YÖNETİM PANELİ ===")
print("NOT: Ürün fiyatlarını sırayla giriniz. Veri girişini bitirmek için 'HESAPLA' yazınız.\n")


sepet_listesi = []


while True:
    girdi = input("Ürün Fiyatı veya Komut: ").strip()

    
    if girdi.upper() == "HESAPLA":
        print("Veri girişi sonlandırıldı. Hesaplama katmanına geçiliyor...")
        
        break

    
    else:
        
        urun_fiyatı = float(girdi)

       
        if urun_fiyatı <= 0:
            print("Hata: Ürün fiyatı sıfır veya negatif olamaz!")
            print("Bu kararsız veri listeye eklenmeden atlanıyor...\n")
            
            continue

        sepet_listesi.append(urun_fiyatı)
        print(f"{urun_fiyatı:.2f} TL sepete eklendi. (Güncel Ürün Adedi: {len(sepet_listesi)})\n")


print("\n=== FATURA DETAY RAPORU ===")
toplam_tutar = 0
urun_sayaci = 1

for fiyat in sepet_listesi:
    print(f"{urun_sayaci}. Ürün Bedeli: {fiyat:.2f} TL")
    toplam_tutar += fiyat
    urun_sayaci += 1

print("---------------------------")
print(f"Sepetteki Toplam Ürün: {len(sepet_listesi)} Adet")
print(f"Net Ödenecek Tutar: {toplam_tutar:.2f} TL")
print("===========================")
