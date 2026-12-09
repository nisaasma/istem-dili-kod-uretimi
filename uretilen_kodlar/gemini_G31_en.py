def turkce_buyuk_harf(metin: str) -> str:
    """Convert Turkish text to uppercase following Turkish casing rules."""
    mapping = {
        "i": "İ",
        "ı": "I",
        "ğ": "Ğ",
        "ü": "Ü",
        "ş": "Ş",
        "ö": "Ö",
        "ç": "Ç",
    }
    return "".join(mapping.get(ch, ch.upper()) for ch in metin)
