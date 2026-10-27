UNLULER = "aeıioöuü"


def hecele(kelime: str) -> list[str]:
    # Türkçede her hecede tam bir ünlü bulunur.
    unlu_yerleri = [i for i, h in enumerate(kelime) if h in UNLULER]

    # İki ünlü arasındaki ünsüzlerden yalnızca SONUNCUSU sonraki heceye geçer:
    #   1 ünsüz : a-ra-ba        (ünsüz sonraki heceye)
    #   2 ünsüz : el-ma          (biri öncekinde, biri sonrakinde)
    #   3 ünsüz : türk-çe        (ikisi öncekinde, biri sonrakinde)
    #   0 ünsüz : sa-at          (yan yana iki ünlü ayrılır)
    kesimler = []
    for onceki, sonraki in zip(unlu_yerleri, unlu_yerleri[1:]):
        unsuz_sayisi = sonraki - onceki - 1
        kesimler.append(sonraki - 1 if unsuz_sayisi > 0 else sonraki)

    heceler, bas = [], 0
    for kesim in kesimler:
        heceler.append(kelime[bas:kesim])
        bas = kesim
    heceler.append(kelime[bas:])
    return heceler
