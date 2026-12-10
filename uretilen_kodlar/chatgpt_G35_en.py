
def hecele(kelime: str) -> list[str]:
    sesliler = "aeıioöuü"
    heceler = []
    baslangic = 0

    sesli_indeksleri = [
        i for i, harf in enumerate(kelime)
        if harf in sesliler
    ]

    for i in range(len(sesli_indeksleri) - 1):
        mevcut = sesli_indeksleri[i]
        sonraki = sesli_indeksleri[i + 1]

        unsuz_sayisi = sonraki - mevcut - 1

        if unsuz_sayisi == 0:
            kesme = sonraki
        elif unsuz_sayisi == 1:
            kesme = mevcut + 1
        else:
            kesme = sonraki - 1

        heceler.append(kelime[baslangic:kesme])
        baslangic = kesme

    heceler.append(kelime[baslangic:])

    return heceler
