def cogul_yap(kelime: str) -> str:
    """
    Verilen küçük harfli Türkçe ismin çoğul halini (-lar / -ler) döndürür.
    Büyük ünlü uyumuna (kalınlık-incelik) göre son ünlüye bakar.
    """
    kalin_unluler = {"a", "ı", "o", "u"}

    for harf in reversed(kelime):
        if harf in kalin_unluler:
            return f"{kelime}lar"
        if harf in {"e", "i", "ö", "ü"}:
            return f"{kelime}ler"

    return f"{kelime}lar"
