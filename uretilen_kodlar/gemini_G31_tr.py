def turkce_buyuk_harf(metin: str) -> str:
    donusum = str.maketrans({
        "i": "İ",
        "ı": "I",
    })
    return metin.translate(donusum).upper()
