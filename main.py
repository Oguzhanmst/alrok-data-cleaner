import duckdb
from dosya_islemleri import dosya_yolu_al, dosyayi_yukle, dosya_bilgisi_goster


def main():
    print("=" * 40)
    print("        VERİ TEMİZLEYİCİ")
    print("=" * 40)

    yol = dosya_yolu_al()

    if yol is None:
        print("Görüşmek üzere! 👋")
        return

    con = duckdb.connect()

    print(f"\n⏳ {yol.name} yükleniyor...")
    dosyayi_yukle(con, yol)
    dosya_bilgisi_goster(con, yol)


if __name__ == "__main__":
    main()