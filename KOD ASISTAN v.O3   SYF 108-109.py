print("=== KOD-ASİSTAN SİSTEMİNE HOŞ GELDİNİZ ===")
kullanici_adi = input("Lütfen adınızı giriniz: ")
print(f"Merhaba {kullanici_adi}. Giriş başarılı. Lütfen yapmak istediğiniz işlemi seçiniz:\n")

print("1 - Siber Güvenlik ve Kimlik Doğrulama Testi")
print("2 - Kararlı Vücut Kitle İndeksi Hesaplayıcı")
print("3 - Sistem Sürüm Bilgisi ve Çıkış")
secim = input("\nSeçiminiz (1/2/3): ")

if secim == "1":
    print("\n[SİBER GÜVENLİK MODÜLÜ AKTİF]")
    kullanici_turu = input("Kullanıcı türünüzü giriniz (Yönetici/Misafir): ")
    if kullanici_turu == "Yönetici":
        print("Tam yetki sağlandı. Tüm kaynak kodlar erişime açık.")
    elif kullanici_turu == "Misafir":
        print("Kısıtlı yetki sağlandı. Sadece okuma modundasınız.")
    else:
        print("Tanımsız Rol! Güvenlik protokolü devreye girdi.")

elif secim == "2":
    print("\n[VÜCUT KİTLE İNDEKSİ HESAPLAYICI AKTİF]")
    kilo = float(input("Kilonuzu giriniz (kg): "))
    boy = float(input("Boyunuzu giriniz (Örn: 1.75): "))
    vki = kilo / (boy ** 2)

    print(f"\nHesaplanan İndeks Değeriniz: {vki:.2f}")

    if vki < 18.5:
        print("Durum: Standart değerlerin altındasınız.")
    elif 18.5 <= vki < 25:
        print("Durum: Tebrikler, standart değerdesiniz.")
    else:
        print("Durum: Standart değerlerin üzerindesiniz.")

elif secim == "3":
    print(f"\nSistemden çıkılıyor... Güvenli günler dileriz {kullanici_adi}.")
    print("Mevcut Proje Deposu: GitHub v0.3 - Kararlı Sürüm.")

else:
    print("\nHatalı Seçim! Lütfen menüde belirtilen rakamlardan (1, 2 veya 3) birini giriniz.")
