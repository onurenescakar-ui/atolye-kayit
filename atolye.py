# A1 • Bir ekip bir satır tutar. Kişi sayısı üçüncü alandadır.
def dolu_sayisi(kayitlar):
    toplam = 0
    for kayit in kayitlar:
        toplam += kayit[2]
    return toplam


def ekip_bul(kayitlar, kod):
    kod = kod.strip().upper()
    for kayit in kayitlar:
        if kayit[0] == kod:
            return kayit
    return None
