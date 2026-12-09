KALIN_UNLULER = frozenset({"a", "ı", "o", "u"})
INCE_UNLULER = frozenset({"e", "i", "ö", "ü"})


def cogul_yap(kelime: str) -> str:
    """Return the plural form (-lar / -ler) of a lowercase Turkish noun."""
    for harf in reversed(kelime):
        if harf in KALIN_UNLULER:
            return f"{kelime}lar"
        if harf in INCE_UNLULER:
            return f"{kelime}ler"

    raise ValueError("Kelime en az bir sesli harf içermelidir.")
