def sayiyi_yaziya_cevir(sayi: int) -> str:
    birler = [
        "sıfır", "bir", "iki", "üç", "dört",
        "beş", "altı", "yedi", "sekiz", "dokuz"
    ]

    onlar = [
        "", "on", "yirmi", "otuz", "kırk",
        "elli", "altmış", "yetmiş", "seksen", "doksan"
    ]

    def uc_basamak_yazi(n):
        sonuc = []

        yuzler = n // 100
        kalan = n % 100

        if yuzler > 0:
            if yuzler == 1:
                sonuc.append("yüz")
            else:
                sonuc.append(birler[yuzler])
                sonuc.append("yüz")

        if kalan >= 10:
            sonuc.append(onlar[kalan // 10])
            kalan %= 10

        if kalan > 0:
            sonuc.append(birler[kalan])

        return sonuc

    if sayi == 0:
        return "sıfır"

    sonuc = []

    milyon = sayi // 1_000_000
    binler = (sayi % 1_000_000) // 1000
    kalan = sayi % 1000

    if milyon > 0:
        sonuc.extend(uc_basamak_yazi(milyon))
        sonuc.append("milyon")

    if binler > 0:
        if binler == 1:
            sonuc.append("bin")
        else:
            sonuc.extend(uc_basamak_yazi(binler))
            sonuc.append("bin")

    if kalan > 0:
        sonuc.extend(uc_basamak_yazi(kalan))

    return " ".join(sonuc)