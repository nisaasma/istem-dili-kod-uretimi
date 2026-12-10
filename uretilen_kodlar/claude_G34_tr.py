def cogul_yap(kelime: str) -> str:
    """
    Verilen Türkçe ismin çoğul halini TDK yazım kurallarına göre döndürür.

    Kural: Ek, büyük ünlü uyumuna göre seçilir.
      - Son ünlü kalın (a, ı, o, u) ise   -> -lar
      - Son ünlü ince  (e, i, ö, ü) ise   -> -ler

    İstisna: Bazı alıntı kelimelerin son ünlüsü kalın olsa da sondaki ünsüz
    ince okunur (ince "l", "saat" gibi). Bu kelimeler -ler eki alır.
    (ör. saat -> saatler, rol -> roller, kalp -> kalpler)
    """
    kalin_unluler = set("aıouâû")
    ince_unluler = set("eiöüî")

    # Büyük ünlü uyumuna uymayan, ince ek alan yaygın kelimeler (TDK)
    ince_ek_alan_istisnalar = {
        "saat", "kalp", "hal", "hâl", "hayal", "rol", "gol", "kontrol",
        "alkol", "petrol", "sembol", "protokol", "usul", "kabul", "mahsul",
        "ihtimal", "istiklal", "istiklâl", "misal", "meal", "sual", "emsal",
        "ihmal", "ihtilal", "ihtilâl", "hilal", "hilâl", "helal", "helâl",
        "moral", "idrak", "iştirak", "infilak", "mahal", "vasat", "harf",
        "etol", "termal", "santral", "general", "liberal", "normal", "metal",
        "total", "lokal", "global", "final", "kanal", "lal", "zevalsiz",
    }
    # Not: "zevalsiz" gibi sıfatlar zaten ince ünlüyle biter; küme yalnızca
    # kalın ünlüyle bitip ince ek alan kelimeler için anlamlıdır.

    if kelime in ince_ek_alan_istisnalar:
        # Son ünlüsü zaten inceyse kural da "ler" verir; istisna ise zorlar.
        return kelime + "ler"

    # Son ünlüyü bul
    for harf in reversed(kelime):
        if harf in kalin_unluler:
            return kelime + "lar"
        if harf in ince_unluler:
            return kelime + "ler"

    # Girdi en az bir ünlü içerdiği için buraya gelinmez
    raise ValueError("Kelime en az bir ünlü içermelidir.")