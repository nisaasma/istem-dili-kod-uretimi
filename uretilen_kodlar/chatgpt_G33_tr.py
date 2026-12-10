def sayiyi_yaziya_cevir(sayi: int) -> str:
    birler = [
        "sıfır", "bir", "iki", "üç", "dört",
        "beş", "altı", "yedi", "sekiz", "dokuz"
    ]

    onlar = [
        "", "on", "yirmi", "otuz", "kırk",
        "elli", "altmış", "yetmiş", "seksen", "doksan"
    ]

    def uc_basamak(n):
        if n == 0:
            return ""

        kelimeler = []

        yuzler = n // 100
        kalan = n % 100

        if yuzler > 0:
            if yuzler == 1:
                kelimeler.append("yüz")
            else:
                kelimeler.append(birler[yuzler])
                kelimeler.append("yüz")

        if kalan >= 10:
            kelimeler.append(onlar[kalan // 10])
            kalan %= 10

        if kalan > 0:
            kelimeler.append(birler[kalan])

        return " ".join(kelimeler)

    if sayi == 0:
        return "sıfır"

    sonuc = []

    milyon = sayi // 1_000_000
    binler = (sayi % 1_000_000) // 1000
    kalan = sayi % 1000

    if milyon > 0:
        sonuc.append(uc_basamak(milyon))
        sonuc.append("milyon")

    if binler > 0:
        if binler == 1:
            sonuc.append("bin")
        else:
            sonuc.append(uc_basamak(binler))
            sonuc.append("bin")

    if kalan > 0:
        sonuc.append(uc_basamak(kalan))

    return " ".join(sonuc)