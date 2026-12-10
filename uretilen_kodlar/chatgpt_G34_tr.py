def cogul_yap(kelime: str) -> str:
    kalin_unluler = "aıou"

    for harf in reversed(kelime):
        if harf in "aeıioöuü":
            ek = "lar" if harf in kalin_unluler else "ler"
            return kelime + ek

    return kelime