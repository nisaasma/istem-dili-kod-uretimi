def ascii_yap(metin: str) -> str:
    """Replace Turkish-specific letters with their closest English alphabet equivalents."""
    donusum_tablosu = str.maketrans({
        "Ç": "C",
        "ç": "c",
        "Ğ": "G",
        "ğ": "g",
        "İ": "I",
        "ı": "i",
        "Ö": "O",
        "ö": "o",
        "Ş": "S",
        "ş": "s",
        "Ü": "U",
        "ü": "u",
    })
    return metin.translate(donusum_tablosu)
