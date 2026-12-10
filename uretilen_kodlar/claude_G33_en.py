def sayiyi_yaziya_cevir(sayi: int) -> str:
    if isinstance(sayi, bool) or not isinstance(sayi, int):
        raise TypeError("sayi bir tam sayı olmalıdır")
    if not 0 <= sayi <= 999_999_999:
        raise ValueError("sayi 0 ile 999999999 arasında olmalıdır")

    if sayi == 0:
        return "sıfır"

    birler = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
    onlar = ["", "on", "yirmi", "otuz", "kırk", "elli",
             "altmış", "yetmiş", "seksen", "doksan"]

    def uc_basamak(n: int) -> list:
        """0-999 arası bir sayıyı kelime listesine çevirir."""
        kelimeler = []
        yuzler, onlar_basamagi, birler_basamagi = n // 100, (n // 10) % 10, n % 10
        if yuzler:
            if yuzler > 1:              # "bir yüz" değil, "yüz"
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

    kelimeler = []
    if milyonlar:
        kelimeler += uc_basamak(milyonlar) + ["milyon"]
    if binler:
        if binler == 1:                 # "bir bin" değil, "bin"
            kelimeler.append("bin")
        else:
            kelimeler += uc_basamak(binler) + ["bin"]
    kelimeler += uc_basamak(kalan)

    return " ".join(kelimeler)