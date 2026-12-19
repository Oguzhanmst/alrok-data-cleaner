import duckdb
from dosya_islemleri import dosya_yolu_al, dosyayi_yukle, dosya_bilgisi_goster
import pyfiglet
from menu import menu_goster, secim_al, temizligi_uygula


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

    con = duckdb.connect()

    print(f"\n⏳ {yol.name} yükleniyor...")
    dosyayi_yukle(con, yol)
    dosya_bilgisi_goster(con, yol)

    menu_goster()
    secimler = secim_al()

    if not secimler:
        print("\nHiçbir işlem yapılmadı. Görüşmek üzere! 👋")
        return

    temizligi_uygula(con, secimler)

    print("\n📋 Temizlenmiş verinin ilk 10 satırı:")
    con.sql("SELECT * FROM veri LIMIT 10").show()


if __name__ == "__main__":
    main()