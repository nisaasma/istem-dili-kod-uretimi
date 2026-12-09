def turkce_buyuk_harf(metin: str) -> str:
    """Convert Turkish text to uppercase following Turkish casing rules.

    In Turkish:
    - Dotted 'i' becomes dotted 'İ'
    - Dotless 'ı' becomes dotless 'I'
    - Other letters (including 'ç', 'ğ', 'ö', 'ş', 'ü') map to their standard uppercase forms
    - Non-letter characters remain unchanged
    """
    ozel_donusum = {
        "i": "İ",
        "ı": "I",
    }
    return "".join(
        ozel_donusum.get(karakter, karakter.upper())
        for karakter in metin
    )
