def cogul_yap(kelime: str) -> str:
    """Verilen küçük harfli Türkçe kelimenin son ünlüsüne göre çoğul halini döndürür."""
    kalin_unluler = {"a", "ı", "o", "u"}
    ince_unluler = {"e", "i", "ö", "ü"}

    for harf in reversed(kelime):
        if harf in kalin_unluler:
            return f"{kelime}lar"
        if harf in ince_unluler:
            return f"{kelime}ler"

    return f"{kelime}lar"
