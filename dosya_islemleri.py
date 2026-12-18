from pathlib import Path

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
            continue

        if not yol.is_file():
            print("❌ Bu bir klasör, lütfen bir dosya seçin.")
            continue

        if yol.suffix.lower() not in DESTEKLENEN_UZANTILAR:
            print(f"❌ Desteklenmeyen uzantı: {yol.suffix}")
            print(f"   Desteklenenler: {', '.join(DESTEKLENEN_UZANTILAR)}")
            continue

        return yol