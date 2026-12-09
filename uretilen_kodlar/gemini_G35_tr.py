def hecele(kelime: str) -> list[str]:
    unluler = set("aeıioöuü")
    heceler: list[str] = []
    n = len(kelime)
    i = 0

    while i < n:
        # Hece başındaki ünsüzleri al
        end = i
        while end < n and kelime[end] not in unluler:
            end += 1

        # Hecenin ünlüsünü al
        if end < n:
            end += 1

        # Sonraki ünlünün konumunu bul
        sonraki_unlu = end
        while sonraki_unlu < n and kelime[sonraki_unlu] not in unluler:
            sonraki_unlu += 1

        if sonraki_unlu < n:
            ara_unsuz_sayisi = sonraki_unlu - end
            # İki ünlü arasında birden fazla ünsüz varsa ilki bu hecede kalır
            if ara_unsuz_sayisi >= 2:
                end += 1
        else:
            # Kelime sonunda kalan ünsüzleri bu heceye ekle
            end = n

        heceler.append(kelime[i:end])
        i = end

    return heceler
