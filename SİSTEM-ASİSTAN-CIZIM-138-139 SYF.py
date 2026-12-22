
import turtle

print("=== KOD-ASİSTAN: AKTİF DÖNDÜRÜLMÜŞ ÜÇGEN DESENİ ===")
print("Grafik penceresi açılıyor, iç içe döngülerin mekanizmasını izleyiniz...\n")


asistan_kalem = turtle.Turtle()
asistan_kalem.speed(0)  # Çizimi hızlandırmak için en yüksek hız (0) modu
asistan_kalem.pencolor("blue")  # Mavi tasarım rengi
asistan_kalem.pensize(2)

# ==============================================================
# MANTIKSAL HİYERARŞİ: İÇ İÇE DÖNGÜ MOTORU
# ==============================================================

for dis_sira in range(36):
    
    for ic_sira in range(3):
        asistan_kalem.forward(120) 
        asistan_kalem.left(120)  

    asistan_kalem.right(10)

print("Algoritma Tamamlandı: 36 adet üçgen, iç içe döngü mimarisiyle işlendi.")
turtle.done()
