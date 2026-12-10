def ascii_yap(metin: str) -> str:
    ceviri = str.maketrans(
        "çğıöşüÇĞİÖŞÜ",
        "cgiosuCGIOSU"
    )
    return metin.translate(ceviri)