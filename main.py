import duckdb
from dosya_islemleri import (
    dosya_yolu_al, dosyayi_yukle, dosya_bilgisi_goster,
    kayit_yeri_sor, yeni_dosya_yolu, dosyayi_kaydet
)
import pyfiglet
from menu import menu_goster, secim_al, temizligi_uygula
import time


def main():

    sirket_adi = pyfiglet.figlet_format("ALROK COMPANY")
    print(sirket_adi)

    print("=" * 40)
    print("           VERİ TEMİZLEYİCİ")
    print("=" * 40)

    yol = dosya_yolu_al()

    if yol is None:
        print("Görüşmek üzere! 👋")
        return

    con = duckdb.connect() #veritabanı baglantısı

    print(f"\n⏳ {yol.name} yükleniyor...")
    dosyayi_yukle(con, yol)
    dosya_bilgisi_goster(con, yol)

    menu_goster()
    secimler = secim_al()

    if not secimler:
        print("\nHiçbir işlem yapılmadı. Görüşmek üzere! 👋")
        return

    baslangic = time.perf_counter()
    temizligi_uygula(con, secimler)
    gecen_sure = time.perf_counter() - baslangic

    print("\n📋 Temizlenmiş verinin ilk 10 satırı:")
    con.sql("SELECT * FROM veri LIMIT 10").show()

    klasor = kayit_yeri_sor(yol)
    yeni_yol = yeni_dosya_yolu(klasor, yol)

    print("\n⏳ Kaydediliyor...")
    dosyayi_kaydet(con, yeni_yol)

    print("\n" + "=" * 40)
    print("✅ İŞLEM TAMAMLANDI")
    print("=" * 40)
    print(f"Dosya adı : {yeni_yol.name}")
    print(f"Konum     : {yeni_yol.parent}")
    print(f"İşlem süresi : {gecen_sure:.3f} saniye")


if __name__ == "__main__":
    main()