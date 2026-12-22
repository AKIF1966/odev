rol_girdisi = input("Rol bilgisini giriniz (yonetici / personel): ").strip()
guvenlik_girdisi = input("Güvenlik derecesini giriniz: ").strip()

# Rol bilgisini küçük harfe dönüştür
rol = rol_girdisi.lower()

# Güvenlik derecesini güvenli şekilde tam sayıya çevir
try:
    guvenlik_derecesi = int(guvenlik_girdisi)
    gecerli_sayi = True
except ValueError:
    guvenlik_derecesi = None
    gecerli_sayi = False

if rol == "yonetici":
    print("Erişim izni verildi. Hoş Geldiniz Sayın Yönetici.")
elif rol == "personel":
    if not gecerli_sayi:
        print("Hatalı güvenlik derecesi girişi! Lütfen tam sayı giriniz.")
    elif guvenlik_derecesi >= 3:
        print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else:
        print("Erişim engellendi. Yetersiz güvenlik derecesi!")
else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")

    
