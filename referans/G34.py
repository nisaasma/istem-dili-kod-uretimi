KALIN_UNLULER = "aıou"
INCE_UNLULER = "eiöü"

# Son ünlüsü kalın olduğu halde ince ek alan (çoğunlukla Arapça kökenli) kelimeler.
# Sondaki ünsüz ince okunduğu için ek de incelir: saat -> saatler
ISTISNALAR = {"saat", "harf", "kalp", "gol", "rol", "hal", "alkol",
              "kontrol", "hayal", "ihtimal", "dikkat"}


def cogul_yap(kelime: str) -> str:
    if kelime in ISTISNALAR:
        return kelime + "ler"
    # Büyük ünlü uyumu: ek, kelimenin SON ünlüsüne uyar
    for harf in reversed(kelime):
        if harf in KALIN_UNLULER:
            return kelime + "lar"
        if harf in INCE_UNLULER:
            return kelime + "ler"
    return kelime + "ler"
