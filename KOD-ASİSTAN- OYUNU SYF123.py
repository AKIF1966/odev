import random

print("=== KOD-ASİSTAN: SAYI TAHMİN OYUNU MODÜLÜ AKTİF ===")
print("Sistem 1 ile 50 arasında gizli bir sayı belirledi. Bulmak için 5 hakkınız var!\n")


gizli_sayi = random.randint(1, 50)
kalan_hak = 5
tahmin_sayaci = 0


while kalan_hak > 0:
    girdi = input(f"Kalan Hakkınız ({kalan_hak}). Tahmininizi giriniz: ").strip()
    tahmin = int(girdi)

   
    if tahmin < 1 or tahmin > 50:
        print("Uyarı: Tahmininiz 1 ile 50 arasında olmalıdır!")
        print("Sistem kararlılığını korumak için bu adım atlanıyor ve hakkınız eksilmiyor.\n")
        
        continue

    
    tahmin_sayaci += 1
    kalan_hak -= 1

 
    if tahmin == gizli_sayi:
        print(f"\nTebrikler! Gizli sayıyı {tahmin_sayaci}. denemenizde buldunuz.")
       
        break
    elif tahmin > gizli_sayi:
        print("İpucu: Daha KÜÇÜK bir sayı girmelisiniz.\n")
    else:
        print("İpucu: Daha BÜYÜK bir sayı girmelisiniz.\n")


if kalan_hak == 0 and tahmin != gizli_sayi:
    print("\nMaalesef tahmin hakkınız bitti ve oyun sonlandı.")
    print(f"Sistemin belirlediği gizli sayı: {gizli_sayi} idi. Bir sonraki sefere başarılar!")

print("\n=== OYUN MODÜLÜ KAPATILDI ===")
