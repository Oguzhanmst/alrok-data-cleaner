import re

TURKCE_HARFLER = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")

def ad_duzenle(ad):
    yeni = ad.strip()
    yeni = yeni.translate(TURKCE_HARFLER)
    yeni = yeni.lower()
    yeni = re.sub(r"[^a-z0-9]+", "_", yeni)
    yeni = yeni.strip("_")

    if yeni == "":
        yeni = "sutun"
    if yeni.isdigit():
        yeni = "s_" + yeni

    return yeni


def satir_say(con):
    return con.execute("SELECT COUNT(*) FROM veri").fetchall()[0][0]

def tekrar_eden_satirlari_sil(con):
    once = satir_say(con)

    con.execute(
        """
        CREATE OR REPLACE TABLE veri AS
        SELECT * FROM veri
        GROUP BY ALL 
        ORDER BY MIN(rowid)
        """
    )

    sonra = satir_say(con)
    return f"{once - sonra} tekrar eden satır silindi ({once} -> {sonra})"

def bos_satirlari_sil(con):
    once = satir_say(con)

    con.execute(
        """
        CREATE OR REPLACE TABLE veri AS
        SELECT * FROM veri
        WHERE rowid NOT IN (
            SELECT rowid FROM veri WHERE COLUMNS(*) IS NULL
        )
        ORDER BY rowid
        """
    )

    sonra = satir_say(con)
    return f"{once - sonra} boş satır silindi ({once} -> {sonra})"

def sutun_adlarini_standartlastir(con):

    eski_adlar = []

    for satir in con.execute("DESCRIBE veri").fetchall():
        eski_adlar.append(satir[0])

    yeni_adlar = []
    for eski in eski_adlar:
        yeni = ad_duzenle(eski)

        #Aynı sütün adından varsa sonuna _2 ekle fazla varsa sayısı arttır.
        aday = yeni
        sayac = 2
        while aday in yeni_adlar:
            aday = f"{yeni}_{sayac}"
            sayac += 1

        yeni_adlar.append(aday)

    secimler = []
    for eski, yeni in zip(eski_adlar, yeni_adlar):
        guvenli_eski = eski.replace('"','""')
        secimler.append(f'"{guvenli_eski}" AS "{yeni}"')

    con.execute(f"CREATE OR REPLACE TABLE veri AS SELECT {', '.join(secimler)} FROM veri")

    degisenler = []
    for eski, yeni in zip(eski_adlar, yeni_adlar):
        if eski != yeni:
            degisenler.append(f"'{eski}' -> '{yeni}'")

    if not degisenler:
        return "Sütun adları zaten düzgün, değişiklik yapılmadı."

    return f"{len(degisenler)} sütun adı düzenlendi:\n     " + "\n     ".join(degisenler)


def bosluklari_temizle(con):

    sutunlar = [(sutun[0], sutun[1]) for sutun in con.execute("DESCRIBE veri").fetchall()]

    ilk_null_sayisi = 0

    secilen = []
    degisen = 0

    for ad,tip in sutunlar:
        if tip == "VARCHAR":
            ifade = f'NULLIF(TRIM(regexp_replace("{ad}", \'\\s+\', \' \', \'g\')), \'\')'
            secilen.append(f'{ifade} AS "{ad}"')
            ilk_null_sayisi += con.execute(f'SELECT COUNT(*) FROM veri WHERE "{ad}" IS NULL').fetchall()[0][0] #Her sütun null sayısı
            degisen += con.execute(f'SELECT COUNT(*) FROM veri WHERE "{ad}" IS DISTINCT FROM {ifade}').fetchall()[0][0]
        else :
            secilen.append(f'"{ad}"')

    if degisen == 0:
        return "Fazla boşluk bulunamadı, değişiklik yapılmadı."

    sql_ifade = ",".join(secilen)
    con.execute(f"CREATE OR REPLACE TABLE veri AS SELECT {sql_ifade} FROM veri")

    mesaj = f"{degisen} hücrede fazla boşluk temizlendi"

    toplanan = [con.execute(f'SELECT COUNT(*) FROM veri WHERE "{ad}" IS NULL').fetchall()[0][0] for ad,tip in sutunlar if tip == "VARCHAR"]
    son_null_sayisi = sum(toplanan)
    bosaltilan = son_null_sayisi - ilk_null_sayisi

    if bosaltilan > 0:
        mesaj += f" ({bosaltilan} hücre tamamen boşaltıldı)"

    return mesaj

TEMIZLIK_ADIMLARI = [
    ("Tekrar eden satırları sil", tekrar_eden_satirlari_sil),
    ("Boş satırları sil", bos_satirlari_sil),
    ("Sütun Adlarını Standartlaştır", sutun_adlarini_standartlastir),
    ("Fazla boşlukları temizle", bosluklari_temizle),
]

ONCE_CALISACAK_ADIMLAR = {sutun_adlarini_standartlastir}

