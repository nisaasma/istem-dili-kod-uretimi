def hecele(kelime: str) -> list[str]:
    unluler = set("aeıioöuü")
    if not kelime:
        return []

    # Her karakteri ünlü (True) veya ünsüz (False) olarak etiketle
    tipler = [ch in unluler for ch in kelime]
    n = len(kelime)

    # Ünlülerin indekslerini bul
    unlu_indeksleri = [i for i, is_v in enumerate(tipler) if is_v]

    # Her hecenin başlangıç indeksini belirle
    baslangiclar = [0]
    for idx in range(len(unlu_indeksleri) - 1):
        v1 = unlu_indeksleri[idx]
        v2 = unlu_indeksleri[idx + 1]
        # İki ünlü arasındaki ünsüz sayısı
        aradaki_unsuz = v2 - v1 - 1

        if aradaki_unsuz == 0:
            # Ünlü + Ünlü -> ikinci ünlü yeni hece başlatır
            baslangiclar.append(v2)
        elif aradaki_unsuz == 1:
            # Ünlü + Ünsüz + Ünlü -> ünsüz sonraki heceye geçer
            baslangiclar.append(v1 + 1)
        elif aradaki_unsuz == 2:
            # Ünlü + Ünsüz1 + Ünsüz2 + Ünlü -> ilk ünsüz kalır, ikinci ünsüz sonraki heceye geçer
            baslangiclar.append(v1 + 2)
        else:
            # 3 veya daha fazla ünsüz -> ilk ikisi kalır, üçüncüsü sonraki heceye geçer
            baslangiclar.append(v1 + 3)

    heceler = []
    for i, bas in enumerate(baslangiclar):
        son = baslangiclar[i + 1] if i + 1 < len(baslangiclar) else n
        heceler.append(kelime[bas:son])

    return heceler
