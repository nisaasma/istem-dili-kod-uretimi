_TURKCE_ASCII_TABLO = str.maketrans(
    "çÇğĞıİöÖşŞüÜ",
    "cCgGiIoOsSuU",
)


def ascii_yap(metin: str) -> str:
    """Replace Turkish-specific letters in the text with their closest ASCII equivalents.

    Uppercase letters stay uppercase and lowercase letters stay lowercase.
    All other characters are left unchanged.

    >>> ascii_yap("Çağrı Şükrü Öztürk, İstanbul'da ığdır!")
    "Cagri Sukru Ozturk, Istanbul'da igdir!"
    """
    return metin.translate(_TURKCE_ASCII_TABLO)