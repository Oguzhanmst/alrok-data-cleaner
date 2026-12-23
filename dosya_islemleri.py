from pathlib import Path
import duckdb

DESTEKLENEN_UZANTILAR = [".csv", ".xlsx"]


def dosya_yolu_al():
    while True:
        girilen = input("\nTemizlenecek dosyanın yolunu girin (çıkmak için q): ").strip()

        if girilen.lower() == "q":
            return None

        # Terminale sürükle-bırak yapıldığında gelen tırnakları ve "\ " işaretlerini temizle
        girilen = girilen.strip("'\"").replace("\\ ", " ")

        yol = Path(girilen).expanduser().resolve()

        if not yol.exists():
            print("❌ Böyle bir dosya bulunamadı, tekrar deneyin.")
            continue #başa dönmek,

        if not yol.is_file():
            print("❌ Bu bir klasör, lütfen bir dosya seçin.")
            continue

        if yol.suffix.lower() not in DESTEKLENEN_UZANTILAR:
            print(f"❌ Desteklenmeyen uzantı: {yol.suffix}")
            print(f"   Desteklenenler: {', '.join(DESTEKLENEN_UZANTILAR)}")
            continue

        return yol


def dosyayi_yukle(con, yol):
    guvenli_yol = str(yol).replace("'", "''")
    uzanti = yol.suffix.lower()

    if uzanti == ".csv":
        okuma = f"read_csv('{guvenli_yol}', all_varchar = true)"
    elif uzanti == ".xlsx":
        con.execute("INSTALL excel")
        con.execute("LOAD excel")
        okuma = f"read_xlsx('{guvenli_yol}', stop_at_empty = false, all_varchar = true)"

    con.execute(f"CREATE OR REPLACE TABLE veri AS SELECT * FROM {okuma}")


def dosya_bilgisi_goster(con, yol):
    toplam_satir = con.execute("SELECT COUNT(*) FROM veri").fetchall()[0][0]
    benzersiz_satir = con.execute("SELECT COUNT(*) FROM (SELECT DISTINCT * FROM veri)").fetchall()[0][0]
    sutun_sayisi = len(con.execute("DESCRIBE veri").fetchall())
    boyut_kb = yol.stat().st_size / 1024

    print("\n" + "-" * 40)
    print("📄 DOSYA BİLGİLERİ")
    print("-" * 40)
    print(f"Dosya adı        : {yol.name}")
    print(f"Boyut            : {boyut_kb:.1f} KB")
    print(f"Satır sayısı     : {toplam_satir}")
    print(f"Sütun sayısı     : {sutun_sayisi}")
    print(f"Tekrar eden satır: {toplam_satir - benzersiz_satir}")

    print("\nSütunlar ve veri tipleri:")
    con.sql("SELECT column_name AS sutun, column_type AS tip FROM (DESCRIBE veri)").show()

    print("İlk 5 satır:")
    con.sql("SELECT * FROM veri LIMIT 5").show()

def kayit_yeri_sor(yol):
    masaustu = Path.home() / "Desktop"

    print("\n💾 Temizlenen dosya nereye kaydedilsin?")
    print("  1. Masaüstü (varsayılan)")
    print("  2. Orijinal dosyanın yanına")

    while True:
        secim = input("Seçiminiz (Enter = 1): ").strip()

        if secim in ("", "1"):
            if masaustu.exists():
                return masaustu
            print("⚠️ Masaüstü bulunamadı, orijinal dosyanın yanına kaydedilecek.")
            return yol.parent

        if secim == "2":
            return yol.parent

        print("❌ Lütfen 1 veya 2 girin.")


def yeni_dosya_yolu(klasor, yol):
    yeni = klasor / f"{yol.stem}_temiz{yol.suffix}"
    sayac = 2
    while yeni.exists():
        yeni = klasor / f"{yol.stem}_temiz_{sayac}{yol.suffix}"
        sayac += 1
    return yeni


def dosyayi_kaydet(con, yeni_yol):
    guvenli_yol = str(yeni_yol).replace("'", "''")
    bicim = yeni_yol.suffix.lower().lstrip(".")
    con.execute(f"COPY veri TO '{guvenli_yol}' WITH (FORMAT {bicim}, HEADER true)")
