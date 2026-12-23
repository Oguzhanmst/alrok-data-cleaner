from temizlik import TEMIZLIK_ADIMLARI, ONCE_CALISACAK_ADIMLAR

def menu_goster():
    print("\n" + "-" * 40)
    print("🧹 TEMİZLİK ADIMLARI")
    print("-" * 40)
    for numara, (ad, _) in enumerate(TEMIZLIK_ADIMLARI, start=1):
        print(f"  {numara}. {ad}")
    print("  0. Çıkış")

def secim_al():
    while True:
        girilen = input("\nUygulanacak adımları sırasıyla yazın (örn: 1 veya 1,2) :").strip()

        if girilen == "0":
            return []

        parcalar = girilen.replace(" ","").split(",")
        secimler = []
        hatali = False

        for parca in parcalar:
            if not parca.isdigit() or not 1 <= int(parca) <= len(TEMIZLIK_ADIMLARI):
                print(f"❌ Geçersiz seçim: '{parca}'")
                hatali = True
                break
            secimler.append(int(parca))

        if not hatali:
            return secimler

def sirayi_duzenle():
    pass
    # --------- BURADA KALDIM -------


def temizligi_uygula(con,secimler):
    print("\n🧽 Dosya temizleniyor...")
    for numara in secimler:
        ad, fonksiyon = TEMIZLIK_ADIMLARI[numara - 1]
        print(f"\n▶ {numara}. {ad}")
        sonuc = fonksiyon(con)
        print(f"  ✅ {sonuc}")

