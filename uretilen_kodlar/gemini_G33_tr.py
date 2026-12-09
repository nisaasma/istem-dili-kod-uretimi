def sayiyi_yaziya_cevir(sayi: int) -> str:
    if not isinstance(sayi, int) or isinstance(sayi, bool) or not (0 <= sayi <= 999_999_999):
        raise ValueError("Sayı 0 ile 999999999 arasında (sınırlar dahil) bir tam sayı olmalıdır.")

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

    kelimeler: list[str] = []

    milyon = sayi // 1_000_000
    bin = (sayi % 1_000_000) // 1_000
    kalan = sayi % 1_000

    if milyon > 0:
        kelimeler.extend(uc_basamak_cevir(milyon))
        kelimeler.append("milyon")

    if bin > 0:
        # Türkçede 1000 için "bir bin" değil "bin" yazılır.
        if bin > 1:
            kelimeler.extend(uc_basamak_cevir(bin))
        kelimeler.append("bin")

    if kalan > 0:
        kelimeler.extend(uc_basamak_cevir(kalan))

    return " ".join(kelimeler)
