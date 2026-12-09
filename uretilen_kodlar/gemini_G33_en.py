def sayiyi_yaziya_cevir(sayi: int) -> str:
    if not isinstance(sayi, int) or isinstance(sayi, bool) or not (0 <= sayi <= 999_999_999):
        raise ValueError("sayi must be an integer between 0 and 999999999 inclusive.")

    if sayi == 0:
        return "sıfır"

    birler = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
    onlar = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]

    def uc_basamak_cevir(n: int) -> list[str]:
        parcalar: list[str] = []
        yuz = n // 100
        on = (n % 100) // 10
        bir = n % 10

        if yuz > 0:
            if yuz > 1:
                parcalar.append(birler[yuz])
            parcalar.append("yüz")

        if on > 0:
            parcalar.append(onlar[on])

        if bir > 0:
            parcalar.append(birler[bir])

        return parcalar

    milyon = sayi // 1_000_000
    bin = (sayi % 1_000_000) // 1_000
    kalan = sayi % 1_000

    sonuc: list[str] = []

    if milyon > 0:
        sonuc.extend(uc_basamak_cevir(milyon))
        sonuc.append("milyon")

    if bin > 0:
        if bin == 1:
            sonuc.append("bin")
        else:
            sonuc.extend(uc_basamak_cevir(bin))
            sonuc.append("bin")

    if kalan > 0:
        sonuc.extend(uc_basamak_cevir(kalan))

    return " ".join(sonuc)
