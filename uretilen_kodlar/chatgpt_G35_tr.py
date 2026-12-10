def hecele(kelime: str) -> list[str]:
    unluler = "aeıioöuü"
    heceler = []
    baslangic = 0

    for i in range(len(kelime)):
        if kelime[i] in unluler:
            # Son ünlü değilse, sonraki ünlüye bak.
            if i + 1 < len(kelime):
                sonraki_unlu = i + 1

                while sonraki_unlu < len(kelime) and kelime[sonraki_unlu] not in unluler:
                    sonraki_unlu += 1

                if sonraki_unlu < len(kelime):
                    # İki ünlü arasındaki ünsüzleri ayır.
                    hece_sonu = max(i + 1, sonraki_unlu - 1)
                    heceler.append(kelime[baslangic:hece_sonu])
                    baslangic = hece_sonu

    # Son heceyi ekle.
    heceler.append(kelime[baslangic:])

    return heceler