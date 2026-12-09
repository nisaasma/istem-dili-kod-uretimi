def turkce_buyuk_harf(metin: str) -> str:
    donusum = str.maketrans({
        "i": "İ",
        "ı": "I",
        "ğ": "Ğ",
        "ü": "Ü",
        "ş": "Ş",
        "ö": "Ö",
        "ç": "Ç",
    })
    return metin.translate(donusum).upper()
