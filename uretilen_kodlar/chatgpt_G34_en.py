def cogul_yap(kelime: str) -> str:
    kalin_unluler = "aıou"
    ince_unluler = "eiöü"

    son_unlu = next(harf for harf in reversed(kelime)
                    if harf in kalin_unluler + ince_unluler)

    ek = "lar" if son_unlu in kalin_unluler else "ler"

    return kelime + ek