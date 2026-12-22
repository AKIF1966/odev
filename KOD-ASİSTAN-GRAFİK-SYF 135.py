
import turtle

print("=== KOD-ASİSTAN: DÖNGÜSEL GRAFİKSEL GÖRSELLEŞTİRME ===")


kenar_sayisi = int(
    input("Çizilmesini istediğiniz çokgenin kenar sayısını giriniz (Örn: 3, 5, 6, 8): ")
)

if kenar_sayisi < 3:
    print("Hata: Bir çokgen oluşturabilmek için en az 3 kenara ihtiyaç vardır!")
else:
    
    donme_acisi = 360 / kenar_sayisi
    print(f"\nHesaplanan Dış Açı: {donme_acisi:.1f} Derece.")
    print("Grafik motoru tetikleniyor, lütfen açılan pencereyi izleyiniz...")

  
    asistan_kalem = turtle.Turtle()
    asistan_kalem.pencolor("purple")  
    asistan_kalem.pensize(3)

    for sira in range(kenar_sayisi):
        asistan_kalem.forward(80)  
        asistan_kalem.right(donme_acisi) 

    print("Görselleştirme algoritması başarıyla tamamlandı.")
    turtle.done()
