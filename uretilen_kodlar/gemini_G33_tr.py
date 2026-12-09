def sayiyi_yaziya_cevir(sayi: int) -> str:
    if not isinstance(sayi, int) or isinstance(sayi, bool):
        raise TypeError("sayi bir tam sayı (int) olmalıdır.")
    if not (0 <= sayi <= 999_999_999):
        raise ValueError("sayi 0 ile 999999999 arasında olmalıdır.")

    if sayi == 0:
        return "sıfır"

    birler = {
        0: "",
        1: "bir",
        2: "iki",
        3: "üç",
        4: "dört",
        5: "beş",
        6: "altı",
        7: "yedi",
        8: "sekiz",
        9: "dokuz",
    }
    onlar = {
        0: "",
        1: "on",
        2: "yirmi",
        3: "otuz",
        4: "kırk",
        5: "elli",
        6: "altmış",
        7: "yetmiş",
        8: "seksen",
        9: "doksan",
    }

    def uc_basamak_cevir(n: int) -> list[str]:
        parcalar: list[str] = []
        yuz = n // 100
        kalan = n % 100
        on = kalan // 10
        bir = kalan % 10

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
    bin = (sayi // 1_000) % 1_000
    kalan_birlik = sayi % 1_000

    if milyon > 0:
        kelimeler.extend(uc_basamak_cevir(milyon))
        kelimeler.append("milyon")

    if bin > 0:
        # Türkçede 1000 için "bir bin" değil "bin" yazılır
        if bin > 1:
            kelimeler.extend(uc_basamak_cevir(bin))
        kelimeler.append("bin")

    if kalan_birlik > 0:
        kelimeler.extend(uc_basamak_cevir(kalan_birlik))

    return " ".join(kelimeler)
