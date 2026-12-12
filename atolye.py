#@title GitHub için yeni mesajları içeren sürümü göster · acik-mesaj
# Yalnızca bu hücrenin çıktısını GitHub’a aktarın.
print(r"""# A1 • Bir ekip bir satır tutar. Kişi sayısı üçüncü alandadır.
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


# A2 • Geçersiz bir başvuruda listeyi değiştirmeden geri dön.
def kayit_ekle(kayitlar, kod, ekip, adet, kapasite):
    kod = kod.strip().upper()
    ekip = ekip.strip()
    adet = adet.strip()

    if not kod or not ekip:
        return "Kod ve ekip adı gerekli."
    if not adet.isdecimal() or len(adet) > 2:
        return "1 ile 99 arasında bir tam sayı girin."
    kisi = int(adet)
    if kisi < 1:
        return "1 ile 99 arasında bir tam sayı girin."
    if ekip_bul(kayitlar, kod) is not None:
        return "Bu kod zaten kayıtlı."

    kalan = kapasite - dolu_sayisi(kayitlar)
    if kisi > kalan:
        return "Yeterli yer yok."

    kayitlar.append([kod, ekip, kisi])
    return "Kayıt alındı."


# A3 • Aynı metni hem ekranda hem dosyada kullan.
def rapor_hazirla(kayitlar, kapasite):
    satirlar = ["ATÖLYE KAYIT RAPORU"]
    if not kayitlar:
        satirlar.append("Henüz kayıt yok.")
    for kod, ekip, kisi in kayitlar:
        satirlar.append(f"{kod} | {ekip} | {kisi} kişi")

    dolu = dolu_sayisi(kayitlar)
    satirlar.append(f"Ekip sayısı: {len(kayitlar)}")
    satirlar.append(f"Dolu: {dolu}/{kapasite}")
    satirlar.append(f"Boş: {kapasite - dolu}")
    return "\n".join(satirlar)


# A4 • İşlem bitince menüye dön. 0 seçildiğinde döngüyü bitir.
def menu(ekle, kapasite):
    kayitlar = []
    while True:
        print("\n1 Ekle   2 Listele   3 Ara   4 Rapor yaz   0 Çık")
        secim = input("Seçim: ").strip()

        if secim == "1":
            kod = input("Ekip kodu: ")
            ekip = input("Ekip adı: ")
            adet = input("Kişi sayısı: ")
            print(ekle(kayitlar, kod, ekip, adet, kapasite))
        elif secim == "2":
            print(rapor_hazirla(kayitlar, kapasite))
        elif secim == "3":
            kod = input("Aranan kod: ")
            kayit = ekip_bul(kayitlar, kod)
            if kayit is None:
                print("Kayıt bulunamadı.")
            else:
                print(kayit[0], kayit[1], kayit[2], "kişi")
        elif secim == "4":
            rapor = rapor_hazirla(kayitlar, kapasite)
            with open("rapor.txt", "w", encoding="utf-8") as dosya:
                dosya.write(rapor)
            print(rapor)
            print("rapor.txt hazır.")
        elif secim == "0":
            print("Oturum kapandı.")
            break
        else:
            print("0, 1, 2, 3 veya 4 seçin.")


# B • Aynı karar, daha açıklayıcı ret mesajı.
def kayit_ekle_b(kayitlar, kod, ekip, adet, kapasite):
    kod = kod.strip().upper()
    ekip = ekip.strip()
    adet = adet.strip()

    if not kod or not ekip:
        return "Kod ve ekip adı gerekli."
    if not adet.isdecimal() or len(adet) > 2:
        return "1 ile 99 arasında bir tam sayı girin."
    kisi = int(adet)
    if kisi < 1:
        return "1 ile 99 arasında bir tam sayı girin."
    if ekip_bul(kayitlar, kod) is not None:
        return "Bu kod zaten kayıtlı."

    kalan = kapasite - dolu_sayisi(kayitlar)
    if kalan == 0:
        return "Kontenjan dolu."
    if kisi > kalan:
        return f"Kalan yer: {kalan}. Eksik yer: {kisi - kalan}."

    kayitlar.append([kod, ekip, kisi])
    return "Kayıt alındı."


menu(kayit_ekle_b, 10)""")
