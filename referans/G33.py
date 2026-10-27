BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def _uc_basamak(n):
    """0-999 arası sayıyı kelime listesine çevirir."""
    kelimeler = []
    yuzler, onlar, birler = n // 100, (n // 10) % 10, n % 10
    if yuzler:
        if yuzler > 1:              # "bir yüz" denmez, sadece "yüz"
            kelimeler.append(BIRLER[yuzler])
        kelimeler.append("yüz")
    if onlar:
        kelimeler.append(ONLAR[onlar])
    if birler:
        kelimeler.append(BIRLER[birler])
    return kelimeler


def sayiyi_yaziya_cevir(sayi: int) -> str:
    if sayi == 0:
        return "sıfır"
    milyonlar, binler, kalan = sayi // 1_000_000, (sayi // 1000) % 1000, sayi % 1000
    kelimeler = []
    if milyonlar:
        kelimeler += _uc_basamak(milyonlar) + ["milyon"]   # "bir milyon" denir
    if binler:
        if binler == 1:
            kelimeler.append("bin")                       # "bir bin" denmez
        else:
            kelimeler += _uc_basamak(binler) + ["bin"]     # "yüz bir bin" denir
    kelimeler += _uc_basamak(kalan)
    return " ".join(kelimeler)
