def sayiyi_yaziya_cevir(sayi: int) -> str:
    if not isinstance(sayi, int) or isinstance(sayi, bool):
        raise TypeError("sayi bir tam sayı olmalıdır")
    if not 0 <= sayi <= 999_999_999:
        raise ValueError("sayi 0 ile 999999999 arasında olmalıdır")

    if sayi == 0:
        return "sıfır"

    birler = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
    onlar = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]

    def uc_basamak(n: int) -> list[str]:
        """0-999 arasındaki sayıyı kelime listesine çevirir."""
        kelimeler = []
        yuzler, kalan = divmod(n, 100)
        onlar_basamagi, birler_basamagi = divmod(kalan, 10)
        if yuzler:
            if yuzler > 1:          # "bir yüz" değil, "yüz"
                kelimeler.append(birler[yuzler])
            kelimeler.append("yüz")
        if onlar_basamagi:
            kelimeler.append(onlar[onlar_basamagi])
        if birler_basamagi:
            kelimeler.append(birler[birler_basamagi])
        return kelimeler

    milyonlar = sayi // 1_000_000
    binler = (sayi // 1_000) % 1_000
    kalan = sayi % 1_000

    sonuc = []
    if milyonlar:
        sonuc += uc_basamak(milyonlar) + ["milyon"]   # "bir milyon" doğru
    if binler:
        if binler == 1:
            sonuc.append("bin")                        # "bir bin" değil, "bin"
        else:
            sonuc += uc_basamak(binler) + ["bin"]
    if kalan:
        sonuc += uc_basamak(kalan)

    return " ".join(sonuc)