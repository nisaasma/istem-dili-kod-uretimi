def hecele(kelime: str) -> list[str]:
    """Türkçe bir kelimeyi hecelerine ayırır.

    >>> hecele("merhaba")
    ['mer', 'ha', 'ba']
    >>> hecele("saat")
    ['sa', 'at']
    >>> hecele("türkçe")
    ['türk', 'çe']
    >>> hecele("kontrol")
    ['kont', 'rol']
    >>> hecele("strateji")
    ['stra', 'te', 'ji']
    >>> hecele("ağaç")
    ['a', 'ğaç']
    >>> hecele("o")
    ['o']
    """
    unluler = set("aeıioöuüâîû")

    unlu_indeksleri = [i for i, harf in enumerate(kelime) if harf in unluler]

    # İlk ünlü hariç her ünlü için yeni hecenin başladığı konumu bul.
    sinirlar = []
    for i in unlu_indeksleri[1:]:
        if kelime[i - 1] in unluler:
            sinirlar.append(i)        # iki ünlü yan yana: araya sınır koy
        else:
            sinirlar.append(i - 1)    # ünlüden önceki tek ünsüz yeni heceye geçer

    heceler = []
    baslangic = 0
    for sinir in sinirlar:
        heceler.append(kelime[baslangic:sinir])
        baslangic = sinir
    heceler.append(kelime[baslangic:])

    return heceler