TURK_ALFABESI = "abcçdefgğhıijklmnoöprsştuüvyz"
_SIRA = {harf: i for i, harf in enumerate(TURK_ALFABESI)}


def turkce_sirala(kelimeler: list[str]) -> list[str]:
    """Verilen Türkçe kelimeleri Türk alfabesi sırasına göre
    sıralanmış yeni bir liste olarak döndürür."""
    return sorted(kelimeler, key=lambda kelime: [_SIRA[harf] for harf in kelime])