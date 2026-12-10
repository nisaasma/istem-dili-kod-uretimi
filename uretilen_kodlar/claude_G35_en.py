def hecele(kelime: str) -> list[str]:
    unluler = set("aeıioöuüâîû")

    # Positions of the vowels. In Turkish, every syllable has exactly one vowel.
    unlu_konumlari = [i for i, harf in enumerate(kelime) if harf in unluler]

    # Find the syllable boundaries.
    kesimler = []
    for onceki, sonraki in zip(unlu_konumlari, unlu_konumlari[1:]):
        if sonraki - onceki == 1:
            # Two vowels side by side: split between them (sa-at, şi-ir).
            kesimler.append(sonraki)
        else:
            # Consonants between the vowels: the last one goes to the next
            # syllable (ka-lem, ar-ka, türk-çe).
            kesimler.append(sonraki - 1)

    heceler = []
    baslangic = 0
    for kesim in kesimler:
        heceler.append(kelime[baslangic:kesim])
        baslangic = kesim
    heceler.append(kelime[baslangic:])
    return heceler