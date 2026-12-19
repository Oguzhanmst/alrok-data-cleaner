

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

TEMIZLIK_ADIMLARI = [
    ("Tekrar eden satırları sil", tekrar_eden_satirlari_sil),
    ("Boş satırları sil", bos_satirlari_sil),
]

