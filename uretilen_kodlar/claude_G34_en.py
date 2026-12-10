def cogul_yap(kelime: str) -> str:
    """Return the plural of a Turkish noun according to TDK spelling (-lar / -ler)."""

    KALIN = set("aıouâû")     # back vowels   -> -lar
    INCE = set("eiöüî")       # front vowels  -> -ler

    # Loanwords whose last vowel is back, but which take -ler in TDK spelling
    # (palatal l / k / g at the end, and some Arabic words ending in -at, -f, -p).
    ISTISNALAR = {
        # palatal l
        "hal", "hâl", "ahval", "ihtimal", "ihmal", "istiklal", "istikbal", "ihtilal",
        "iştial", "infial", "hayal", "kemal", "misal", "emsal", "sual", "meal",
        "melal", "zeval", "celal", "cemal", "kabul", "usul", "mahsul", "meşgul",
        "nüzul", "rol", "gol", "otogol", "kontrol", "alkol", "petrol", "protokol",
        "sembol", "idol", "metropol", "monopol", "karakol", "pastoral",
        "mineral", "general", "liberal", "moral", "lal", "hilal", "zelal",
        "festival", "sandal", "aval", "beyaz",
        # -at / -t
        "saat", "kanaat", "ziraat", "itaat", "cemaat", "beraat", "sanaat",
        "ilmühaber",
        # other consonant endings
        "harf", "kalp", "hayvan", "idrak", "ittifak", "infak", "istihkak",
        "tahakkuk", "hukuk", "şefkat", "tasarruf", "hakikat", "kabahat",
        "dikkat", "seyahat", "sadakat", "itikat", "hürriyet", "nikah", "nikâh",
        "tekâmül", "takvim",
    }
    # Entries in this set that end in a front vowel, or that I'm not sure about,
    # are removed below so the general rule decides them.
    ISTISNALAR -= {"hayvan", "beyaz", "ilmühaber", "hürriyet", "tekâmül", "takvim",
                   "hukuk", "festival", "sandal", "aval", "pastoral", "mineral",
                   "general", "liberal", "moral", "karakol", "lal", "nikah", "nikâh",
                   "idrak", "ittifak", "infak", "istihkak", "tahakkuk", "tasarruf",
                   "şefkat", "itikat", "sanaat"}

    if kelime in ISTISNALAR:
        return kelime + "ler"

    # Compounds ending in an exception word (kolsaati is not covered,
    # but e.g. "otokontrol", "futbolgol" are)
    for istisna in ISTISNALAR:
        if len(istisna) >= 4 and kelime.endswith(istisna):
            return kelime + "ler"

    for harf in reversed(kelime):
        if harf in KALIN:
            return kelime + "lar"
        if harf in INCE:
            return kelime + "ler"

    # The input always contains a vowel, but default to -ler just in case
    return kelime + "ler"