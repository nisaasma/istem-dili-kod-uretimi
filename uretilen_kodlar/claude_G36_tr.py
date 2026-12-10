_TURKCE_ASCII_TABLOSU = str.maketrans({
    "ç": "c", "Ç": "C",
    "ğ": "g", "Ğ": "G",
    "ı": "i", "İ": "I",
    "ö": "o", "Ö": "O",
    "ş": "s", "Ş": "S",
    "ü": "u", "Ü": "U",
    # Şapkalı harfler (ör. "kâr", "hâlâ", "millî")
    "â": "a", "Â": "A",
    "î": "i", "Î": "I",
    "û": "u", "Û": "U",
})


def ascii_yap(metin: str) -> str:
    """Türkçeye özgü harfleri İngiliz alfabesindeki karşılıklarıyla değiştirir.

    Büyük harfler büyük, küçük harfler küçük kalır.
    Diğer tüm karakterler olduğu gibi bırakılır.

    >>> ascii_yap("Çağrı Işık, İstanbul'da şöyle düşündü.")
    "Cagri Isik, Istanbul'da soyle dusundu."
    >>> ascii_yap("ÖĞRENCİ_ŞÜKRÜ-123")
    'OGRENCI_SUKRU-123'
    """
    return metin.translate(_TURKCE_ASCII_TABLOSU)


if __name__ == "__main__":
    import doctest
    doctest.testmod()